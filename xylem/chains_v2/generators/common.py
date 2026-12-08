"""Shared pieces of the chain generators: port lookup, the per-chain plan, value naming, literal formatting, and the
small source rewrites some languages need to put several port files in one compilation unit.

Naming (every generator, every language):
  chain input  `$in.px`  -> `in_px`
  scalar step  `$s3`     -> `v_s3`
  tuple element `$s10[1]` -> `v_s10_1`   (a whole-tuple ref `$s10` used as arguments spreads to v_s10_0, v_s10_1, ...)
These are also the element labels of spec.segments() (`in.px`, `s3`, `s10[1]`), so a segment's in/out lists map 1:1
onto variable names.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from .. import spec as S
from ...bench2 import langs

REPO_ROOT = S.REPO_ROOT
EXAMPLES = REPO_ROOT / "examples"
BUILD_ROOT = REPO_ROOT / "build" / "chains_v2"  # build/ is never pushed

EXT_TO_BACKEND = {ext: b for b, ext in langs.EXT.items()}

SHORT = {"python": "py", "c": "c", "rust": "rs", "cpp": "cpp", "zig": "zig", "nim": "nim", "go": "go", "java": "java",
         "kotlin": "kt", "javascript": "js", "typescript": "ts", "julia": "jl", "dart": "dart", "lua": "lua",
         "ruby": "rb", "perl": "pl", "php": "php"}


# --------------------------------------------------------------------------------------------------------------
# ports


class PortIndex:
    """(backend, job) -> port file. Uses langs.port_path (the stem rule the driver uses) and falls back to the
    `xylem:job` header every port carries (e.g. Java `math.double` lives in DoubleValue.java)."""

    def __init__(self, examples: Path = EXAMPLES):
        self.examples = Path(examples)
        self._by_header: dict = {}
        for p in sorted(self.examples.iterdir()):
            b = EXT_TO_BACKEND.get(p.suffix[1:])
            if not b or not p.is_file():
                continue
            try:
                head = p.read_text(encoding="utf-8", errors="replace")[:600]
            except OSError:
                continue
            m = re.search(r"xylem:job\s+(\S+)", head)
            if m:
                self._by_header.setdefault((b, m.group(1)), str(p))
        self._cache: dict = {}

    def path(self, backend: str, job: str) -> str | None:
        key = (backend, job)
        if key not in self._cache:
            p = langs.port_path(backend, job) if backend in langs.EXT else None
            self._cache[key] = p or self._by_header.get(key)
        return self._cache[key]

    def function(self, backend: str, job: str) -> str:
        return langs.port_function(backend, self.path(backend, job))

    def signature_problem(self, backend: str, job: str) -> str | None:
        """None if the port can carry chain values (type rule: floats in, floats out), else why not. Typed languages
        only: an integer type in the entry signature (e.g. Rust `approach_rs(current: i32, ..) -> i32`) means the
        port computes something else on float inputs. Dynamic languages can't be checked here (integrity runs do)."""
        p = self.path(backend, job)
        if not p or backend not in _INT_TYPES:
            return None
        fn = self.function(backend, job)
        text = Path(p).read_text(encoding="utf-8", errors="replace")
        i = text.find(fn + "(")
        if i < 0:
            return None
        j = min([k for k in (text.find("{", i), text.find("=", i) if backend in ("kotlin", "nim") else -1)
                 if k > 0] or [len(text)])
        sig = text[i:j]
        bad = re.findall(_INT_TYPES[backend], sig)
        return f"integer-typed signature ({', '.join(sorted(set(bad)))}): {sig.strip()[:120]}" if bad else None

    def usable(self, backend: str, job: str) -> bool:
        return bool(self.path(backend, job)) and self.signature_problem(backend, job) is None

    def covers(self, backend: str, jobs) -> bool:
        return all(self.usable(backend, j) for j in jobs)

    def missing(self, backend: str, jobs) -> list:
        """Jobs without a usable port: no file, or a file whose signature breaks the type rule."""
        return [j for j in jobs if not self.usable(backend, j)]


_INT_TYPES = {
    "rust": r"\b(?:i8|i16|i32|i64|i128|isize|u8|u16|u32|u64|u128|usize|bool)\b",
    "c": r"\b(?:int|long|short|char|bool|_Bool|unsigned)\b",
    "cpp": r"\b(?:int|long|short|char|bool|unsigned)\b",
    "zig": r"\b(?:i8|i16|i32|i64|u8|u16|u32|u64|usize|isize|bool|c_int)\b",
    "go": r"\b(?:int|int8|int16|int32|int64|uint|uint32|uint64|bool)\b",
    "java": r"\b(?:int|long|short|byte|boolean)\b",
    "kotlin": r"\b(?:Int|Long|Short|Byte|Boolean)\b",
    "nim": r"\b(?:int|int32|int64|uint|bool)\b",
    "dart": r"\b(?:int|bool)\b",
    "typescript": r"\b(?:boolean|bigint)\b",
}

_PORTS: PortIndex | None = None


def ports() -> PortIndex:
    global _PORTS
    if _PORTS is None:
        _PORTS = PortIndex()
    return _PORTS


# --------------------------------------------------------------------------------------------------------------
# the per-chain plan


def var(label: str) -> str:
    """Element label -> variable name (`in.px` -> in_px, `s3` -> v_s3, `s10[1]` -> v_s10_1)."""
    if label.startswith("in."):
        return "in_" + label[3:]
    if "[" in label:
        base, idx = label[:-1].split("[")
        return f"v_{base}_{idx}"
    return "v_" + label


def lit(v) -> str:
    """A float literal valid in all 17 languages (shortest round-trip repr, always with a '.' or an exponent)."""
    r = repr(float(v))
    if r in ("inf", "-inf", "nan"):
        raise ValueError(f"non-finite literal {v!r}")
    return r


@dataclass(frozen=True)
class Arg:
    kind: str  # "var" | "lit"
    text: str  # variable name (language-neutral) or literal text
    label: str = ""  # element label for vars


@dataclass
class StepPlan:
    sid: str
    job: str
    nret: int  # floats returned: 1 = scalar, k > 1 = tuple
    args: list  # list[Arg], tuples already spread

    @property
    def labels(self) -> list:
        """Element labels this step produces."""
        return [self.sid] if self.nret == 1 else [f"{self.sid}[{i}]" for i in range(self.nret)]


@dataclass
class ChainPlan:
    spec: object  # spec.ChainSpec
    truth: dict  # {"cases": [...]} as _python_truth.json
    steps: list  # list[StepPlan]
    arity: dict  # step id -> nret
    outputs: list  # output element labels, flattened in order
    used: set = field(default_factory=set)  # element labels read by a step or in output

    @property
    def inputs(self) -> list:
        return list(self.spec.inputs)

    @property
    def jobs(self) -> list:
        return [s.job for s in self.steps]

    def cases(self) -> list:
        """Harness cases: one row of floats per case, in `inputs` order."""
        return [[float(c[k]) for k in self.spec.inputs] for c in self.spec.cases]

    def expected(self, trace: bool = False) -> list:
        """Per-case flat expected output (Python truth); trace=True -> every step element in declaration order."""
        out = []
        for c in self.truth["cases"]:
            if not trace:
                out.append([float(x) for x in c["output"]])
            else:
                row = []
                for sid, val, _k in c["trace"]:
                    row.extend(float(x) for x in (val if isinstance(val, list) else [val]))
                out.append(row)
        return out

    def trace_labels(self) -> list:
        return [lab for s in self.steps for lab in s.labels]


def _spread(ref, ar: dict) -> list:
    if ref.kind == "lit":
        return [Arg("lit", lit(ref.value))]
    if ref.kind == "in":
        return [Arg("var", var(ref.label()), ref.label())]
    if ref.index is not None or ar.get(ref.name, 1) == 1:
        return [Arg("var", var(ref.label()), ref.label())]
    return [Arg("var", var(f"{ref.name}[{i}]"), f"{ref.name}[{i}]") for i in range(ar[ref.name])]


def plan(spec_obj, truth: dict | None = None, catalog=None) -> ChainPlan:
    """Build the plan of a (valid) chain spec. Truth defaults to the bundled truth for bundled chains, else it is
    computed from the catalog's Python functions (spec.python_truth)."""
    if truth is None:
        bundled = S.load_truth()
        truth = bundled.get(spec_obj.id) if spec_obj.id in bundled and \
            S.canonical(bundled[spec_obj.id]["cases"][0]["inputs"]) == S.canonical(spec_obj.cases[0]) else None
        if truth is None:
            truth = S.python_truth(spec_obj, catalog)
    ar = S.arity(spec_obj, truth["cases"][0])
    steps = []
    used = set()
    for s in spec_obj.steps:
        args = [a for r in s.args for a in _spread(r, ar)]
        used.update(a.label for a in args if a.kind == "var")
        steps.append(StepPlan(s.id, s.job, ar[s.id], args))
    outs = []
    for r in spec_obj.output:
        for a in _spread(r, ar):
            outs.append(a.label)
    used.update(outs)
    return ChainPlan(spec_obj, truth, steps, ar, outs, used)


# --------------------------------------------------------------------------------------------------------------
# source rewrites for one-unit builds


def top_level_functions(text: str, backend: str) -> list:
    """Names of top-level function definitions in a port (helpers + the entry), per language syntax."""
    pats = {
        "c": r"^(?:static\s+)?(?:inline\s+)?(?:const\s+)?[A-Za-z_]\w*[\s\*]+([A-Za-z_]\w*)\s*\([^;{]*\)\s*\{",
        "nim": r"^(?:proc|func)\s+([A-Za-z_]\w*)\*?\s*[\(\[]",
        "go": r"^func\s+([A-Za-z_]\w*)\s*\(",
        "kotlin": r"^(?:private\s+|internal\s+|public\s+)?(?:inline\s+)?fun\s+([A-Za-z_]\w*)\s*\(",
    }
    return re.findall(pats[backend], text, flags=re.M)


def rename_helpers(text: str, backend: str, entry: str, suffix: str) -> tuple[str, list]:
    """Rename every top-level function except `entry` to `<name><suffix>` inside this one file (word-boundary
    replace), so helpers with the same name in two ports (py_mod, pyFloatMod, ...) don't collide in one unit."""
    names = [n for n in dict.fromkeys(top_level_functions(text, backend)) if n != entry]
    for n in names:
        text = re.sub(rf"\b{re.escape(n)}\b", n + suffix, text)
    return text, names


def struct_fields(text: str, backend: str, fn: str) -> list | None:
    """Field accessors (in order) of the struct a native/JVM port returns, or None for a scalar/tuple return."""
    if backend == "rust":
        m = re.search(rf"fn\s+{re.escape(fn)}\s*\([^)]*\)\s*->\s*([^{{]+)\{{", text)
        ret = m.group(1).strip() if m else ""
        if ret.startswith("("):
            return [str(i) for i in range(ret.count(",") + 1)]
        sm = re.search(rf"struct\s+{re.escape(ret)}\s*\{{([^}}]*)\}}", text)
        if sm:
            return re.findall(r"(\w+)\s*:\s*f64", sm.group(1))
        sm = re.search(rf"struct\s+{re.escape(ret)}\s*\(([^)]*)\)", text)
        if sm:
            return [str(i) for i in range(sm.group(1).count("f64"))]
        return None
    if backend == "zig":
        m = re.search(rf"fn\s+{re.escape(fn)}\s*\([^)]*\)\s*(\w+)", text)
        ret = m.group(1) if m else ""
        sm = re.search(rf"const\s+{re.escape(ret)}\s*=\s*(?:extern\s+)?struct\s*\{{([^}}]*)\}}", text)
        return re.findall(r"(\w+)\s*:\s*f64", sm.group(1)) if sm else None
    if backend == "c":
        m = re.search(rf"(?:struct\s+)?(\w+)\s+{re.escape(fn)}\s*\(", text)
        ret = m.group(1) if m else ""
        sm = re.search(rf"struct\s+{re.escape(ret)}\s*\{{([^}}]*)\}}", text) or \
            re.search(rf"typedef\s+struct\s*\w*\s*\{{([^}}]*)\}}\s*{re.escape(ret)}\s*;", text)
        return re.findall(r"double\s+(\w+)\s*;", sm.group(1)) if sm else None
    if backend == "java":
        m = re.search(rf"static\s+([\w.]+)\s+{re.escape(fn)}\s*\(", text)
        ret = (m.group(1) if m else "").split(".")[-1]
        rm = re.search(rf"record\s+{re.escape(ret)}\s*\(([^)]*)\)", text)
        return [x.split()[-1] + "()" for x in rm.group(1).split(",")] if rm else None
    raise ValueError(backend)


def segment_layout(plan: ChainPlan, step_langs: list, host: str, unsegmented: bool = False) -> list:
    """[(k, spec.Segment)] numbered 1.. in declaration order. unsegmented=True (P2u): every non-host step is its own
    segment even when its neighbour is in the same language (spec.segments merges equal labels, so each step gets a
    unique label first and the real language is put back)."""
    import dataclasses
    labels = [lg if (lg == host or not unsegmented) else f"{lg}#{i}" for i, lg in enumerate(step_langs)]
    segs = S.segments(plan.spec, labels, host, plan.arity)
    out = []
    for k, sg in enumerate(segs, 1):
        out.append((k, dataclasses.replace(sg, lang=sg.lang.split("#")[0])))
    return out


def host_visible(plan: ChainPlan, step_langs: list, host: str, layout: list) -> list:
    """Every element the host holds, in declaration order (trace builds of mixed setups)."""
    seg_of = {sid: sg for _k, sg in layout for sid in sg.step_ids}
    out = []
    for s, lg in zip(plan.steps, step_langs):
        if s.sid in seg_of:
            out += [lab for lab in s.labels if lab in seg_of[s.sid].outs]
        else:
            out += s.labels
    return out


def digest(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:16]


def fwd(p) -> str:
    return str(p).replace("\\", "/")


def read(p) -> str:
    return Path(p).read_text(encoding="utf-8")


@dataclass
class Artifact:
    """One buildable setup: the host harness backend plus everything it needs.

    sources: files handed to langs.target(sources=...) (host side). For load-at-start hosts the first file is loaded.
    fn / arity / nout: the chain entry point the harness calls (inputs in spec order, flattened outputs).
    native: [(lang, {file: text})] native libraries the runner builds first; their DLL paths replace
      `@@XY_LIB_<lang>@@` in `sources`.
    extra_flags: extra runtime flags for the host command (Deno FFI: --allow-ffi).
    outputs: element labels of the flattened output, in order (trace builds: every element the host sees).
    """
    setup_id: str
    backend: str
    sources: dict
    fn: str
    arity: int
    nout: int
    outputs: list
    native: list = field(default_factory=list)
    extra_flags: list = field(default_factory=list)
    harness: str | None = None
    notes: list = field(default_factory=list)
