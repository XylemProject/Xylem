"""Chain spec layer (chain benchmark v2, design step 1).

Parser, ref resolver, DAG validator, topology derivation, segment in/out computation, type rule and Python truth +
trace for chain specs. No toolchain needed: everything here runs on the catalog's own Python reference functions.

Design (locked): handoffs/2026-12-08-0911-xylem-chain-benchmark-design-finalization/CHAIN_DEFINITIONS.md
  rule 1  acyclic by construction: a ref may only name an earlier-declared step
  rule 2  execution order = declaration order (nothing here reorders)
  rule 3  no dead steps: every step's output is read later or appears in `output`
  rule 4  type rule: every intermediate value is a finite float or a tuple of finite floats
  rule 5  topology is derived from the refs; an optional `topology` field is only checked against it

Refs: `$in.name`, `$sN`, `$sN[i]`, `$prev`, `$prev[i]`. Anything that isn't a string starting with `$` is a literal.
Legacy specs (`examples/chain_*.json`) load too: `name` -> `job`, missing step ids -> s1..sN, missing cases -> one
empty case.

CLI:
  python -m xylem.chains_v2.spec verify      reproduce the bundled Python truth (exactly; C8 within its libm
                                             tolerance) and print the topology table
  python -m xylem.chains_v2.spec validate F  validate spec files, exit 1 on the first invalid one
"""
from __future__ import annotations

import importlib.util
import json
import math
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
REPO_ROOT = PACKAGE_DIR.parent.parent
CHAINS_DIR = PACKAGE_DIR / "chains"
TRUTH_FILE = CHAINS_DIR / "_python_truth.json"

DEFAULT_TOLERANCE = {"rel": 1e-9, "abs": 1e-12}

# C8 libm tolerance (tasks 2026-12-08-1230 and -1322, Chasen 2026-12-08). C8's 16-step trig/log chain differs between
# glibc libm (Linux) and UCRT libm (Windows) at ~1e-13: IEEE-754 rounding, not wrong answers. C8 gets this named
# absolute tolerance everywhere it is compared: its chain file's `tolerance.abs` (pinned equal to this constant by
# test_spec), the chain tests, and the Python-truth check (truth_match). The one place this value lives in code.
C8_LIBM_ABS_TOLERANCE = 1e-10
# Chains whose Python-truth check compares within the chain's own tolerance instead of bit-for-bit. Every other
# chain's truth check stays exact.
LIBM_TOLERANT_CHAINS = ("C8-heavy16",)

_REF = re.compile(r"^\$(prev|s[A-Za-z0-9_]+|in\.[A-Za-z_]\w*)(?:\[(\d+)\])?$")


# --------------------------------------------------------------------------------------------------------------
# errors


@dataclass(frozen=True)
class SpecIssue:
    code: str  # forward_ref | cycle | dead_step | unknown_step | unknown_input | bad_ref | ...
    message: str
    step: str | None = None


class SpecError(ValueError):
    """Raised for an invalid spec. `.issues` holds every problem found, `.codes` their codes."""

    def __init__(self, issues: list[SpecIssue], chain_id: str = "?"):
        self.issues = list(issues)
        self.chain_id = chain_id
        super().__init__(f"{chain_id}: " + "; ".join(f"[{i.code}] {i.message}" for i in self.issues))

    @property
    def codes(self) -> set[str]:
        return {i.code for i in self.issues}


class TypeRuleError(ValueError):
    """A step produced a value that may not cross a handoff (int, bool, None, non-finite, bad tuple index)."""


# --------------------------------------------------------------------------------------------------------------
# data model


@dataclass(frozen=True)
class Ref:
    kind: str  # "in" | "step" | "lit"
    name: str | None = None  # input name or step id ($prev is resolved to the step id)
    index: int | None = None
    value: object = None  # literal value
    text: str = ""

    def label(self) -> str:
        """`s11[1]`, `s3`, `in.px`: the form the topology table uses."""
        base = f"in.{self.name}" if self.kind == "in" else str(self.name)
        return base if self.index is None else f"{base}[{self.index}]"


@dataclass(frozen=True)
class Step:
    id: str
    job: str
    args: tuple[Ref, ...]
    raw_args: tuple


@dataclass
class ChainSpec:
    id: str
    inputs: list[str]
    cases: list[dict]
    steps: list[Step]
    output: list[Ref]
    tolerance: dict
    raw: dict = field(repr=False, default_factory=dict)

    @property
    def step_ids(self) -> list[str]:
        return [s.id for s in self.steps]

    def step(self, sid: str) -> Step:
        for s in self.steps:
            if s.id == sid:
                return s
        raise KeyError(sid)


@dataclass(frozen=True)
class Topology:
    kind: str  # "linear" | "dag"
    preds: dict  # step id -> list of step ids it reads (declaration order)
    critical_path: int
    non_adjacent: list  # "s3<-s1", "s13<-s11[1]": step refs that skip the immediate predecessor
    roots: list  # steps that read no step


@dataclass(frozen=True)
class Segment:
    """A maximal run of consecutive steps (declaration order) in one non-host language. Costs one crossing in and
    one out. `ins` / `outs` are the flattened float elements that cross, e.g. `in.px`, `s1`, `s10[0]`."""
    lang: str
    start: int  # index into steps, inclusive
    end: int  # inclusive
    step_ids: tuple
    ins: tuple
    outs: tuple

    @property
    def w_in(self) -> int:
        return len(self.ins)

    @property
    def w_out(self) -> int:
        return len(self.outs)


# --------------------------------------------------------------------------------------------------------------
# parsing


def parse_ref(arg, prev_id: str | None) -> Ref:
    """Parse one argument. Raises SpecError(bad_ref) on a malformed `$` ref, or `$prev` at the first step."""
    if not (isinstance(arg, str) and arg.startswith("$")):
        return Ref("lit", value=arg, text=repr(arg))
    m = _REF.match(arg)
    if not m:
        raise SpecError([SpecIssue("bad_ref", f"malformed ref {arg!r}")])
    body, idx = m.group(1), m.group(2)
    idx = None if idx is None else int(idx)
    if body.startswith("in."):
        return Ref("in", body[3:], idx, text=arg)
    if body == "prev":
        if prev_id is None:
            raise SpecError([SpecIssue("bad_ref", "$prev used by the first step")])
        return Ref("step", prev_id, idx, text=arg)
    return Ref("step", body, idx, text=arg)


def _normalise_legacy(d: dict, fallback_id: str) -> dict:
    d = dict(d)
    d.setdefault("id", d.get("name") if isinstance(d.get("name"), str) and "steps" in d else fallback_id)
    steps = []
    for i, s in enumerate(d.get("steps") or [], 1):
        s = dict(s)
        if "job" not in s and "name" in s:
            s["job"] = s["name"]
        s.setdefault("id", f"s{i}")
        steps.append(s)
    d["steps"] = steps
    if "cases" not in d:
        d["cases"] = [{}]
    d.setdefault("inputs", sorted({k for c in d["cases"] for k in c}))
    if "output" not in d and steps:
        d["output"] = [f"${steps[-1]['id']}"]
    return d


def parse_spec(d: dict, fallback_id: str = "chain", validate_spec: bool = True) -> ChainSpec:
    """dict -> ChainSpec. With validate_spec (the default) every rule is checked and SpecError lists every issue."""
    d = _normalise_legacy(d, fallback_id)
    cid = str(d["id"])
    issues: list[SpecIssue] = []

    steps: list[Step] = []
    seen: set[str] = set()
    prev_id = None
    for s in d["steps"]:
        sid = s.get("id")
        if not isinstance(sid, str) or not sid:
            issues.append(SpecIssue("bad_step", f"step without an id: {s!r}"))
            continue
        if sid in seen:
            issues.append(SpecIssue("duplicate_step", f"step id {sid} declared twice", sid))
        if sid.startswith("in.") or sid == "prev":
            issues.append(SpecIssue("bad_step", f"reserved step id {sid}", sid))
        seen.add(sid)
        if not isinstance(s.get("job"), str) or not s["job"]:
            issues.append(SpecIssue("bad_step", f"{sid} has no job", sid))
        refs = []
        for a in s.get("args") or []:
            try:
                refs.append(parse_ref(a, prev_id))
            except SpecError as e:
                issues.extend(SpecIssue(i.code, f"{sid}: {i.message}", sid) for i in e.issues)
        steps.append(Step(sid, s.get("job") or "", tuple(refs), tuple(s.get("args") or [])))
        prev_id = sid

    outputs = []
    for o in d.get("output") or []:
        try:
            outputs.append(parse_ref(o, prev_id))
        except SpecError as e:
            issues.extend(SpecIssue(i.code, f"output: {i.message}", None) for i in e.issues)

    tol = dict(DEFAULT_TOLERANCE)
    tol.update(d.get("tolerance") or {})
    spec = ChainSpec(cid, list(d.get("inputs") or []), list(d["cases"]), steps, outputs, tol, d)
    if validate_spec:
        issues.extend(validate(spec))
        if issues:
            raise SpecError(issues, cid)
    elif issues:
        raise SpecError(issues, cid)
    return spec


def load_spec(path, validate_spec: bool = True) -> ChainSpec:
    p = Path(path)
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    return parse_spec(d, fallback_id=p.name.split(".")[0], validate_spec=validate_spec)


# --------------------------------------------------------------------------------------------------------------
# validation (rules 1, 3, 5 + structure; rule 4 is checked on values in evaluate())


def _find_cycle(ids: list[str], edges: dict) -> list[str] | None:
    """edges: step -> set of steps it reads, in any declaration position. Returns one cycle or None."""
    state: dict = {}
    stack: list[str] = []

    def visit(n):
        state[n] = 1
        stack.append(n)
        for m in sorted(edges.get(n, ()), key=ids.index):
            if state.get(m) == 1:
                return stack[stack.index(m):] + [m]
            if m not in state:
                c = visit(m)
                if c:
                    return c
        stack.pop()
        state[n] = 2
        return None

    for n in ids:
        if n not in state:
            c = visit(n)
            if c:
                return c
    return None


def validate(spec: ChainSpec) -> list[SpecIssue]:
    """Every rule violation in the spec (empty list = valid)."""
    issues: list[SpecIssue] = []
    ids = spec.step_ids
    pos = {sid: i for i, sid in enumerate(ids)}
    if not spec.steps:
        issues.append(SpecIssue("empty", "chain has no steps"))
        return issues
    if not spec.output:
        issues.append(SpecIssue("no_output", "chain has no output"))
    inputs = set(spec.inputs)
    for c in spec.cases:
        missing = inputs - set(c)
        extra = set(c) - inputs
        if missing or extra:
            issues.append(SpecIssue("bad_case", f"case {c!r}: missing {sorted(missing)}, unknown {sorted(extra)}"))

    # graph over every step ref, regardless of declaration position (so a cycle is named as a cycle)
    edges = {sid: set() for sid in ids}
    for s in spec.steps:
        for r in s.args:
            if r.kind == "in" and r.name not in inputs:
                issues.append(SpecIssue("unknown_input", f"{s.id} reads unknown input {r.text}", s.id))
            if r.kind == "step":
                if r.name not in pos:
                    issues.append(SpecIssue("unknown_step", f"{s.id} reads unknown step {r.text}", s.id))
                else:
                    edges[s.id].add(r.name)

    cycle = _find_cycle(ids, edges)
    in_cycle = set(cycle or [])
    if cycle:
        issues.append(SpecIssue("cycle", "cycle (A -> B = A reads B): " + " -> ".join(cycle), cycle[0]))
    for s in spec.steps:  # rule 1
        for r in s.args:
            if r.kind == "step" and r.name in pos and pos[r.name] >= pos[s.id]:
                if s.id in in_cycle and r.name in in_cycle:
                    continue  # already reported as the cycle
                issues.append(SpecIssue("forward_ref", f"{s.id} reads {r.text}, declared at or after it", s.id))

    for r in spec.output:
        if r.kind != "step":
            issues.append(SpecIssue("bad_output", f"output {r.text} must name a step"))
        elif r.name not in pos:
            issues.append(SpecIssue("unknown_step", f"output names unknown step {r.text}"))

    read = {r.name for s in spec.steps for r in s.args if r.kind == "step"}  # rule 3
    read |= {r.name for r in spec.output if r.kind == "step"}
    for sid in ids:
        if sid not in read:
            issues.append(SpecIssue("dead_step", f"{sid}'s output is never read and is not in output", sid))

    for k in ("rel", "abs"):
        v = spec.tolerance.get(k)
        if not isinstance(v, (int, float)) or isinstance(v, bool) or v < 0 or not math.isfinite(v):
            issues.append(SpecIssue("bad_tolerance", f"tolerance.{k} = {v!r}"))
    if not any(i.code == "bad_tolerance" for i in issues):  # design §4.5: loosening needs a written reason
        if (spec.tolerance["rel"] > DEFAULT_TOLERANCE["rel"] or spec.tolerance["abs"] > DEFAULT_TOLERANCE["abs"]) \
                and not str(spec.raw.get("tolerance_reason") or "").strip():
            issues.append(SpecIssue("tolerance_unjustified",
                                    "tolerance looser than rel 1e-9 / abs 1e-12 without a tolerance_reason"))

    if not issues:  # rule 5
        declared = spec.raw.get("topology")
        if declared is not None:
            derived = derive_topology(spec).kind
            if declared != derived:
                issues.append(SpecIssue("topology_mismatch", f"declares topology {declared!r}, refs give {derived!r}"))
    return issues


# --------------------------------------------------------------------------------------------------------------
# topology (rule 5)


def derive_topology(spec: ChainSpec) -> Topology:
    """Linear = every step except the first reads exactly one earlier step, its immediate predecessor (chain inputs
    as parameters are fine). Anything else is dag."""
    ids = spec.step_ids
    preds, non_adj, depth = {}, [], {}
    for i, s in enumerate(spec.steps):
        ps = []
        for r in s.args:
            if r.kind != "step":
                continue
            if r.name not in ps:
                ps.append(r.name)
            if i > 0 and r.name != ids[i - 1]:
                lab = f"{s.id}<-{r.label()}"
                if lab not in non_adj:
                    non_adj.append(lab)
        ps.sort(key=ids.index)
        preds[s.id] = ps
        depth[s.id] = 1 + max((depth[p] for p in ps), default=0)
    linear = all(preds[ids[i]] == ([ids[i - 1]] if i else []) for i in range(len(ids)))
    roots = [sid for sid in ids if not preds[sid]]
    return Topology("linear" if linear else "dag", preds, max(depth.values()), non_adj, roots)


# --------------------------------------------------------------------------------------------------------------
# evaluation: Python truth + trace, type rule (rule 4)


def kind_of(v) -> str:
    if isinstance(v, bool):
        return "bool"
    if isinstance(v, float):
        return "float"
    if isinstance(v, int):
        return "int"
    if v is None:
        return "None"
    if isinstance(v, tuple):
        return "tuple(" + ",".join(kind_of(x) for x in v) + ")"
    return type(v).__name__


def type_problem(v) -> str | None:
    """None if v may cross a handoff (rule 4), else the reason."""
    k = kind_of(v)
    if "float" not in k or "int" in k or "None" in k or "bool" in k:
        return f"returned {k} {v!r}"
    flat = v if isinstance(v, tuple) else (v,)
    if any(not math.isfinite(x) for x in flat):
        return f"non-finite {v!r}"
    return None


class PythonCatalog:
    """The catalog's own Python reference functions, resolved through library/*.json (the files Xylem hashes)."""

    def __init__(self, root=REPO_ROOT):
        self.root = Path(root)
        self.index: dict = {}
        for f in sorted((self.root / "library").glob("*.json")):
            with open(f, encoding="utf-8") as fh:
                d = json.load(fh)
            if (d.get("language") or "python") == "python" and d.get("job"):
                self.index.setdefault(d["job"], d)
        self._fns: dict = {}

    def entry(self, job: str) -> dict:
        if job not in self.index:
            raise KeyError(f"no Python reference for job {job}")
        return self.index[job]

    def source_path(self, job: str) -> Path:
        return self.root / self.entry(job)["source_file"].replace("\\", "/")

    def function(self, job: str):
        if job not in self._fns:
            d = self.entry(job)
            src = self.source_path(job)
            mspec = importlib.util.spec_from_file_location("xy_chain_" + d["function_name"], src)
            mod = importlib.util.module_from_spec(mspec)
            mspec.loader.exec_module(mod)
            self._fns[job] = getattr(mod, d["function_name"])
        return self._fns[job]

    def stem(self, job: str) -> str:
        return self.source_path(job).stem


def resolve(ref: Ref, env: dict):
    """env: {"in": case dict, <step id>: value}."""
    if ref.kind == "lit":
        return ref.value
    val = env["in"][ref.name] if ref.kind == "in" else env[ref.name]
    if ref.index is None:
        return val
    if not isinstance(val, tuple) or ref.index >= len(val):
        raise TypeRuleError(f"{ref.text}: index {ref.index} into {kind_of(val)} {val!r}")
    return val[ref.index]


def flatten_output(spec: ChainSpec, env: dict) -> list:
    out = []
    for r in spec.output:
        v = resolve(r, env)
        out.extend(v if isinstance(v, tuple) else [v])
    return out


def evaluate_case(spec: ChainSpec, case: dict, call) -> dict:
    """Run one case in declaration order (rule 2). `call(step, args) -> value`. Returns
    {"inputs", "output", "trace", "problems"}: trace rows are [step id, value (tuple -> list), kind]."""
    env = {"in": case}
    trace, problems = [], []
    for s in spec.steps:
        args = [resolve(r, env) for r in s.args]
        val = call(s, args)
        env[s.id] = val
        trace.append([s.id, list(val) if isinstance(val, tuple) else val, kind_of(val)])
        p = type_problem(val)
        if p:
            problems.append(f"{s.id} {s.job} {p}")
    return {"inputs": case, "output": flatten_output(spec, env), "trace": trace, "problems": problems}


def python_truth(spec: ChainSpec, catalog: PythonCatalog | None = None) -> dict:
    """Python truth + per-step trace for every case, in the `_python_truth.json` shape:
    {"cases": [{"inputs", "output", "trace"}], "problems": [...]}"""
    catalog = catalog or PythonCatalog()
    cases, problems = [], []
    for case in spec.cases:
        r = evaluate_case(spec, case, lambda s, a: catalog.function(s.job)(*a))
        problems.extend(r.pop("problems"))
        cases.append(r)
    return {"cases": cases, "problems": problems}


def arity(spec: ChainSpec, case_result: dict) -> dict:
    """step id -> number of floats it returns, read from a truth/trace case."""
    return {row[0]: (len(row[1]) if isinstance(row[1], list) else 1) for row in case_result["trace"]}


def within_tolerance(got, want, tol: dict) -> bool:
    """Design §4.3: |a-b| <= abs + rel*|b|, element-wise."""
    if len(got) != len(want):
        return False
    return all(math.isfinite(a) and abs(a - b) <= tol["abs"] + tol["rel"] * abs(b) for a, b in zip(got, want))


def canonical(obj) -> str:
    """Exact textual form used for "reproduces exactly": shortest-repr floats, so equal text <=> equal bits."""
    return json.dumps(obj, sort_keys=True)


def _flat(v) -> list:
    return list(v) if isinstance(v, (list, tuple)) else [v]


def truth_match(spec: ChainSpec, got: dict, want: dict) -> str | None:
    """Compare one recomputed truth case ({"inputs", "output", "trace"}) with the stored one.
    "exact" if they are bit-for-bit equal. For a chain in LIBM_TOLERANT_CHAINS, "tolerance" if inputs, step ids,
    value kinds and widths are identical and every trace value and output is within the chain's own tolerance (the
    same within_tolerance() the chain tests use). Otherwise None."""
    if canonical(got) == canonical(want):
        return "exact"
    if spec.id not in LIBM_TOLERANT_CHAINS or canonical(got.get("inputs")) != canonical(want.get("inputs")):
        return None
    gt, wt = got.get("trace") or [], want.get("trace") or []
    if len(gt) != len(wt):
        return None
    for (gs, gv, gk), (ws, wv, wk) in zip(gt, wt):
        if gs != ws or gk != wk or not within_tolerance(_flat(gv), _flat(wv), spec.tolerance):
            return None
    if not within_tolerance(_flat(got.get("output")), _flat(want.get("output")), spec.tolerance):
        return None
    return "tolerance"


# --------------------------------------------------------------------------------------------------------------
# segments (MIX_PATTERNS.md "Segments in DAG chains")


def _elements(ref: Ref, ar: dict) -> list[str]:
    if ref.kind == "lit":
        return []
    if ref.kind == "in":
        return [ref.label()]
    if ref.index is not None or ar.get(ref.name, 1) == 1:
        return [ref.label()]
    return [f"{ref.name}[{i}]" for i in range(ar[ref.name])]


def segments(spec: ChainSpec, langs: list[str], host: str, ar: dict) -> list[Segment]:
    """Segments for one setup. langs[i] = language of step i; steps in `host` stay in the host. ar = arity()."""
    if len(langs) != len(spec.steps):
        raise ValueError("one language per step")
    ids = spec.step_ids
    runs, i = [], 0
    while i < len(ids):
        j = i
        while j + 1 < len(ids) and langs[j + 1] == langs[i]:
            j += 1
        if langs[i] != host:
            runs.append((i, j))
        i = j + 1
    out_refs = [(len(ids), r) for r in spec.output]  # outputs count as read after the last step
    reads = [(k, r) for k, s in enumerate(spec.steps) for r in s.args] + out_refs
    segs = []
    for a, b in runs:
        inside = set(ids[a:b + 1])
        ins: list[str] = []
        for k in range(a, b + 1):
            for r in spec.steps[k].args:
                if r.kind == "lit" or (r.kind == "step" and r.name in inside):
                    continue
                for e in _elements(r, ar):
                    if e not in ins:
                        ins.append(e)
        outs: list[str] = []
        for k, r in reads:
            if r.kind == "step" and r.name in inside and not (a <= k <= b):
                for e in _elements(r, ar):
                    if e not in outs:
                        outs.append(e)
        order = {sid: n for n, sid in enumerate(ids)}
        outs.sort(key=lambda e: (order[e.split("[")[0]], int(e.split("[")[1][:-1]) if "[" in e else -1))
        segs.append(Segment(langs[a], a, b, tuple(ids[a:b + 1]), tuple(ins), tuple(outs)))
    return segs


# --------------------------------------------------------------------------------------------------------------
# bundled chains


CHAIN_ORDER = ["C1-vec-steer", "C2-scalar-short", "C3-collision", "C4-color", "C5-physics-step", "C6-deep24",
               "C7-cheap16", "C8-heavy16"]


def bundled_chains() -> dict:
    return {cid: load_spec(CHAINS_DIR / f"{cid}.chain.json") for cid in CHAIN_ORDER}


def load_truth(path=TRUTH_FILE) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def verify_truth(chains: dict | None = None, truth: dict | None = None, catalog: PythonCatalog | None = None) -> dict:
    """Recompute Python truth for every chain and compare it with the stored truth (inputs, output, trace) through
    truth_match(): bit-for-bit, except C8 (LIBM_TOLERANT_CHAINS), which may also match within its libm tolerance.
    Returns {chain id: {"cases": n, "exact": k, "within_tolerance": t, "mismatches": [...], "problems": [...]}};
    a chain passes when exact + within_tolerance == cases."""
    chains = chains or bundled_chains()
    truth = truth or load_truth()
    catalog = catalog or PythonCatalog()
    report = {}
    for cid, spec in chains.items():
        got = python_truth(spec, catalog)
        want = truth[cid]["cases"]
        mism = []
        exact = tol = 0
        for n, (g, w) in enumerate(zip(got["cases"], want)):
            m = truth_match(spec, g, w)
            if m == "exact":
                exact += 1
            elif m == "tolerance":
                tol += 1
            else:
                mism.append(n)
        if len(got["cases"]) != len(want):
            mism.append("case count")
        report[cid] = {"cases": len(want), "exact": exact, "within_tolerance": tol, "mismatches": mism,
                       "problems": got["problems"]}
    return report


def _main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("verify", "validate"):
        print(__doc__)
        return 2
    if argv[0] == "validate":
        rc = 0
        for p in argv[1:]:
            try:
                s = load_spec(p)
                print(f"OK      {p}  ({s.id}, {derive_topology(s).kind})")
            except SpecError as e:
                print(f"INVALID {p}  {sorted(e.codes)}  {e}")
                rc = 1
        return rc
    chains = bundled_chains()
    rep = verify_truth(chains)
    total = sum(r["cases"] for r in rep.values())
    exact = sum(r["exact"] for r in rep.values())
    tol = sum(r["within_tolerance"] for r in rep.values())
    print(f"{'chain':16s} {'topology':8s} {'steps':>5s} {'crit':>4s}  {'truth':7s} roots / non-adjacent step refs")
    for cid, spec in chains.items():
        t = derive_topology(spec)
        r = rep[cid]
        cell = f"{r['exact'] + r['within_tolerance']}/{r['cases']}" + ("~" if r["within_tolerance"] else "")
        print(f"{cid:16s} {t.kind:8s} {len(spec.steps):5d} {t.critical_path:4d}  {cell:7s} "
              f"{','.join(t.roots)} / {', '.join(t.non_adjacent) or 'none'}")
        for p in r["problems"]:
            print("   type-rule problem:", p)
    print(f"Python truth reproduced: {exact + tol}/{total} cases (inputs + output + full trace); {exact} exact, "
          f"{tol} within C8's libm tolerance (~)")
    return 0 if exact + tol == total and all(not r["problems"] for r in rep.values()) else 1


if __name__ == "__main__":
    sys.exit(_main(sys.argv[1:]))
