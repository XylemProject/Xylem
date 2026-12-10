"""Chain runner (chain benchmark v2): chain spec -> setups -> one buildable artifact per setup -> bench2 timing.

Design: handoffs/2026-12-08-0911-xylem-chain-benchmark-design-finalization (MIX_PATTERNS.md, CHAIN_DEFINITIONS.md),
timing policy: xylem/bench2/driver.py (v2). This module only plans, generates, builds and calls the driver; it does
not change the spec layer or the driver.

Setups (MIX_PATTERNS.md):
  P1        pure, one per backend with full (type-correct) port coverage, H0 only          phase 1
  P1n       P1 with cross-step inlining forbidden (C, C++, Rust, Zig, Nim): fusion control  phase 1
  P2 / P2u  Python host, hot steps native (Rust > C++ > C), segmented / one crossing each   phase 1
  P5g/P5a   routing variants, Python host and C++ host; need step_ns + F0 crossing costs  phase 1 (after F0)
  P5-today  the P5 choice through Xylem's registry dispatch (H2 / H3), mandatory baseline  phase 1
  P3        Deno host, every Rust/C++/C-portable step native (P3-sbv | P3-outptr)          phase 2
  P4-mix    Deno host, physics -> Go, hot math/render -> Rust, glue in TS                  phase 3

Handoff classes per chain evaluation (MIX_PATTERNS.md table; a call = 2 crossings, in and out):
  H0  adjacent steps (declaration order) inside one language unit: nothing crosses
  H1  native host -> native segment (C++ host -> Rust), per segment x 2
  H2  managed/interpreted host -> native, in-process FFI (ctypes, Deno.dlopen), per segment x 2
  H3  cross-process pipe (P5-today's pipe backends), per call x 2

CLI:
  python -m xylem.chains_v2.runner plan [--chains C1,..]                 setups per chain (nothing built)
  python -m xylem.chains_v2.runner integrity [--chains] [--patterns]     build + untimed correctness on all cases
  python -m xylem.chains_v2.runner smoke [--out DIR] [--quick]           inc -> inc -> inc through P1-python, timed
  python -m xylem.chains_v2.runner today-probe [--chains] [--md] [--json] P5-today candidate exclusions (untimed)

Task 2026-12-08-1230 (Chasen's decisions 2026-12-08 12:20-12:25):
  §3a  Rust approach/wrap_value int-only: pure-Rust P1/P1n of C2/C6 listed as incomplete; Rust out of P5's
       candidates for those steps (rust_float_gap, PORT_GAP_LOG.md). Live check: clears itself once fixed.
  §3b  C8 hot list (HOT_LIST_OVERRIDES), locked by task 2026-12-08-1322 with Chasen's rulings on s5/s14/s15/s16
       (radians, wrap_degrees_safe, saturate_safe glue; triangle_wave_safe hot): 13 hot, 3 glue. Superseded by the
       C8 chain-level override (Chasen 2026-12-08 14:10 CT): all 16 C8 steps hot, so P2 = 1 Rust segment, 2 crossings.
  §3c  P5-today for all 8 chains; backends that can't run are excluded per chain (P5_TODAY_EXCLUSIONS.md).
  §3d  P5-today child processes pinned to the parent's CPU (child_pinning.py): pinned serial dispatch.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from collections import Counter
from dataclasses import dataclass, field

from . import spec as S
from .generators import common as G
from .generators import native_segments as NS
from .generators import p1_pure, p2_python_host, p3_deno_host, p4_mix, p5_routing, p5_today
from ..bench2 import driver as D
from ..bench2 import langs as LG

PATTERNS = ("P1", "P1n", "P2", "P2u", "P5g", "P5a", "P5-today", "P3", "P4-mix")
PHASE = {"P1": 1, "P1n": 1, "P2": 1, "P2u": 1, "P5g": 1, "P5a": 1, "P5-today": 1, "P3": 2, "P4-mix": 3}
NATIVE_FALLBACK = ("rust", "cpp", "c")  # hot-step native language order (MIX_PATTERNS.md "Hot set")

# --------------------------------------------------------------------------------------------------------------
# hot set (MIX_PATTERNS.md, a fixed human rule; P5 is the data-driven one)

_HOT_MATH = re.compile(r"^(?:.*_deg|sinc|sqrt.*|hypot.*|exp.*|log.*|noise.*|damp|normalize_.*|rotate_.*|reflect_.*|"
                       r"project_.*|dot_.*|length_.*|smooth.*step.*)$")


def is_hot(job: str) -> bool:
    ns, _, name = job.split(":", 1)[-1].partition(".")
    if ns in ("physics", "render"):
        return True
    return ns == "math" and bool(_HOT_MATH.match(name))


# Per-chain hot lists that take the place of is_hot() for one chain: every step of the chain as
# (step id, job, "hot" | "glue"), so the override refuses to apply to an edited chain. Locked C8 list (tasks
# 2026-12-08-1230 §3b and -1322 fix 5; chains/C8-heavy16.HOT_LIST.md): all 16 steps hot.
#
# C8 chain-level override (Chasen 2026-12-08 14:10 CT): All 16 steps marked hot because C8 is defined in
# CHAIN_DEFINITIONS.md as the "all hot -> one Rust segment -> 2 crossings" test case for P2's best-case segmentation.
# Strict hot/glue rule (MIX_PATTERNS.md) would mark radians, wrap_degrees_safe, saturate_safe as glue, which would
# fragment C8 into 3 pieces / 6 crossings and destroy its scientific purpose. Override preserves C8's designed test
# property. The underlying rule remains unchanged for all other chains.
# HOT_LIST_RULINGS keeps the earlier per-step readings under the strict rule (task 1322 fix 5) for the record only;
# the override above decides C8's hot list.
HOT_LIST_RULINGS = {
    "C8-heavy16": {
        "s5": ("glue", "one-flop deg x pi/180 conversion, not libm"),
        "s14": ("glue", "'wrap' is explicitly in the glue list"),
        "s15": ("hot", "multi-flop generation, real computation"),
        "s16": ("glue", "clamp = min/max pair = implicit glue"),
    },
}
HOT_LIST_OVERRIDES = {
    "C8-heavy16": (
        ("s1", "xylem:math.sin_deg", "hot"), ("s2", "xylem:math.acos_deg", "hot"),
        ("s3", "xylem:math.cos_deg", "hot"), ("s4", "xylem:math.asin_deg", "hot"),
        ("s5", "xylem:math.radians", "hot"), ("s6", "xylem:math.sinc", "hot"),
        ("s7", "xylem:math.hypot_safe", "hot"), ("s8", "xylem:math.smootherstep_safe", "hot"),
        ("s9", "xylem:math.noise1_safe", "hot"), ("s10", "xylem:math.hypot3", "hot"),
        ("s11", "xylem:math.log1p", "hot"), ("s12", "xylem:math.expm1", "hot"),
        ("s13", "xylem:math.atan_deg", "hot"), ("s14", "xylem:math.wrap_degrees_safe", "hot"),
        ("s15", "xylem:math.triangle_wave_safe", "hot"), ("s16", "xylem:math.saturate_safe", "hot"),
    ),
}


def hot_steps(plan) -> set:
    """Step ids that are hot in this chain: the chain's override list if it has one, else is_hot() per step."""
    ov = HOT_LIST_OVERRIDES.get(plan.spec.id)
    if ov is None:
        return {s.sid for s in plan.steps if is_hot(s.job)}
    have = [(s.sid, s.job) for s in plan.steps]
    listed = [(sid, job) for sid, job, _cls in ov]
    if listed != have:
        stale = [x for x in listed if x not in have] + [x for x in have if x not in listed]
        raise ValueError(f"{plan.spec.id}: hot-list override doesn't match the chain any more: {stale}")
    return {sid for sid, _job, cls in ov if cls == "hot"}


# Rust float gap (task 2026-12-08-1230 §3a; PORT_GAP_LOG.md at the repo root). Rust approach()/wrap_value() were
# written for i32 and can't carry chain floats. While the live port still has the integer signature: pure-Rust
# P1/P1n of a chain that needs them is reported incomplete (never built or timed), and Rust is removed from P5's
# candidates for those steps, so the Director picks the next-best language. The check is live
# (PortIndex.signature_problem), so the markers clear themselves once task 2026-12-08-1226's f64 ports land.
RUST_FLOAT_GAP_JOBS = ("xylem:math.approach", "xylem:math.wrap_value")
RUST_FLOAT_GAP_MARKER = "incomplete — Rust float gap in approach/wrap_value"


def rust_float_gap(plan) -> list:
    """[(step id, job)] of this chain's steps whose Rust port exists but is still integer-typed."""
    return [(s.sid, s.job) for s in plan.steps
            if s.job in RUST_FLOAT_GAP_JOBS and G.ports().path("rust", s.job)
            and G.ports().signature_problem("rust", s.job) is not None]


def native_for(job: str, order=NATIVE_FALLBACK) -> str | None:
    for lg in order:
        if G.ports().usable(lg, job):
            return lg
    return None


# --------------------------------------------------------------------------------------------------------------
# setups

# Pipe-step cap per route, timing pool only (task 2026-12-08-2115, Chasen 2026-12-08). A route that needs more than
# DEFAULT_PIPE_STEP_CAP cross-process pipe steps is refused by time_setup() and flagged for architectural review:
# it would thrash child-process restarts inside the timed loop, and chunk-aware routing should avoid it. P5-today is
# exempt (None = unlimited). It is the uncapped status-quo baseline, and those restarts are part of what it measures.
# The override is keyed by pattern so it survives sweep plan.json round-trips, which don't store the field.
DEFAULT_PIPE_STEP_CAP = 3
PIPE_STEP_CAP = {"P5-today": None}
_PATTERN_DEFAULT = object()


@dataclass
class Setup:
    chain: str
    pattern: str
    host: str
    langs: tuple  # language of each step, declaration order
    abi: str = ""  # "" | "ctypes-sbv" | "deno-sbv" | "deno-outptr" | "cpp-fnptr"
    notes: list = field(default_factory=list)
    incomplete: str = ""  # non-empty: listed so the gap is visible, but never built or timed (the reason)
    # max cross-process pipe steps when timed; None = unlimited. Default: PIPE_STEP_CAP for the pattern, else 3.
    pipe_step_cap: int | None = _PATTERN_DEFAULT  # type: ignore[assignment]

    def __post_init__(self):
        if self.pipe_step_cap is _PATTERN_DEFAULT:
            self.pipe_step_cap = PIPE_STEP_CAP.get(self.pattern, DEFAULT_PIPE_STEP_CAP)

    @property
    def id(self) -> str:
        c = Counter(lg for lg in self.langs if lg != self.host)
        tail = "".join(f"+{G.SHORT[lg]}({n})" for lg, n in sorted(c.items(), key=lambda x: (-x[1], x[0])))
        pat = self.pattern
        if pat == "P3":
            pat = "P3-" + self.abi.split("-")[-1]
        if pat in ("P1", "P1n"):
            return f"{self.chain}:{pat}/{G.SHORT[self.host]}"
        return f"{self.chain}:{pat}/{G.SHORT[self.host]}{tail}"

    @property
    def phase(self) -> int:
        return PHASE[self.pattern]


def handoffs(setup: Setup, plan: G.ChainPlan) -> dict:
    """{"H0": n, "H1": n, "H2": n, "H3": n} per chain evaluation."""
    h = Counter({"H0": 0, "H1": 0, "H2": 0, "H3": 0})
    langs = list(setup.langs)
    if setup.pattern == "P5-today":
        for lg in langs:
            if lg == "python":
                continue
            h["H2" if lg in p5_today.IN_PROCESS else "H3"] += 2
        unit = [("host" if lg == "python" else f"call{i}") for i, lg in enumerate(langs)]
    elif setup.pattern in ("P1", "P1n"):
        unit = ["host"] * len(langs)
    else:
        layout = G.segment_layout(plan, langs, setup.host, unsegmented=setup.pattern == "P2u")
        cls = "H1" if setup.host in ("cpp", "c", "rust") else "H2"
        h[cls] += 2 * len(layout)
        seg_of = {sid: k for k, sg in layout for sid in sg.step_ids}
        unit = [seg_of.get(s.sid, "host") for s in plan.steps]
    h["H0"] = sum(1 for a, b in zip(unit, unit[1:]) if a == b)
    return dict(h)


def pipe_steps(setup: Setup) -> int:
    """Steps of this route that dispatch through a cross-process pipe. In P5-today, that is every step outside
    Python that today's registry doesn't load in-process (H3). In the generated-host patterns, it is any non-host
    step whose language has no in-process segment (NS.SEG_LANGS); today's generators never produce one. P1/P1n: 0."""
    if setup.pattern == "P5-today":
        return sum(1 for lg in setup.langs if lg != "python" and lg not in p5_today.IN_PROCESS)
    if setup.pattern in ("P1", "P1n"):
        return 0
    return sum(1 for lg in setup.langs if lg != setup.host and lg not in NS.SEG_LANGS)


class PipeStepCapExceeded(RuntimeError):
    """A route needs more pipe steps than its pipe_step_cap allows in the timing pool: refused and flagged for
    architectural review (chunk-aware routing should avoid it)."""


def check_pipe_step_cap(setup: Setup) -> int:
    """Number of pipe steps; raises PipeStepCapExceeded if the route's cap is set and exceeded."""
    n = pipe_steps(setup)
    if setup.pipe_step_cap is not None and n > setup.pipe_step_cap:
        raise PipeStepCapExceeded(f"{setup.id}: {n} pipe steps > pipe_step_cap {setup.pipe_step_cap} "
                                  f"(timing pool); flagged for architectural review")
    return n


def p1_setups(plan: G.ChainPlan) -> list:
    out = []
    gap = rust_float_gap(plan)
    for b in p1_pure.P1_BACKENDS:
        if G.ports().covers(b, plan.jobs):
            out.append(Setup(plan.spec.id, "P1", b, (b,) * len(plan.steps)))
            if b in p1_pure.NOINLINE:
                out.append(Setup(plan.spec.id, "P1n", b, (b,) * len(plan.steps)))
        elif b == "rust" and gap and set(G.ports().missing(b, plan.jobs)) <= set(RUST_FLOAT_GAP_JOBS):
            note = f"{RUST_FLOAT_GAP_MARKER}: " + ", ".join(f"{sid} {job}" for sid, job in gap) + \
                " (PORT_GAP_LOG.md; follow-up task 2026-12-08-1226)"
            for pat in ("P1", "P1n"):
                out.append(Setup(plan.spec.id, pat, b, (b,) * len(plan.steps), notes=[note],
                                 incomplete=RUST_FLOAT_GAP_MARKER))
    return out


def _hot_assignment(plan, host, glue_lang, notes):
    langs = []
    hot = hot_steps(plan)
    for s in plan.steps:
        if s.sid in hot:
            lg = native_for(s.job)
            if lg is None:
                notes.append(f"{s.sid} {s.job}: hot, no native port -> stays in {glue_lang}")
                lg = glue_lang
            elif lg != NATIVE_FALLBACK[0]:
                notes.append(f"{s.sid} {s.job}: hot, fallback {lg} (no usable {NATIVE_FALLBACK[0]} port)")
            langs.append(lg)
        else:
            langs.append(glue_lang)
    return tuple(langs)


def p2_setups(plan: G.ChainPlan) -> list:
    notes = []
    langs = _hot_assignment(plan, "python", "python", notes)
    if all(lg == "python" for lg in langs):
        notes.append("no hot step: P2 = P1-python")
    return [Setup(plan.spec.id, "P2", "python", langs, "ctypes-sbv", list(notes)),
            Setup(plan.spec.id, "P2u", "python", langs, "ctypes-sbv", list(notes))]


def p3_setup(plan: G.ChainPlan, abi: str) -> Setup:
    notes = []
    langs = []
    for s in plan.steps:
        lg = native_for(s.job)
        if lg is None and not G.ports().usable("typescript", s.job):
            raise LookupError(f"P3: {s.job} has neither a native nor a TS port")
        langs.append(lg or "typescript")
        if lg and lg != "rust":
            notes.append(f"{s.sid} {s.job}: native fallback {lg}")
    return Setup(plan.spec.id, "P3", "typescript", tuple(langs), f"deno-{abi}", notes)


def p4_setup(plan: G.ChainPlan, abi: str) -> Setup:
    notes = []
    langs = []
    hot = hot_steps(plan)
    for s in plan.steps:
        ns = s.job.split(":", 1)[-1].split(".")[0]
        if ns == "physics" and G.ports().usable("go", s.job):
            langs.append("go")
        elif ns in ("math", "render") and s.sid in hot and native_for(s.job):
            langs.append(native_for(s.job))
        else:
            if ns == "physics":
                notes.append(f"{s.sid} {s.job}: no Go port -> TS")
            langs.append("typescript")
    return Setup(plan.spec.id, "P4-mix", "typescript", tuple(langs), f"deno-{abi}", notes)


def p5_setups(plan: G.ChainPlan, step_ns: dict, crossing: p5_routing.CrossingModel, today_candidates=None,
               today_exclusions: dict | None = None) -> list:
    """P5g + P5a for the Python and C++ hosts, and P5-today, from phase-1 measurements (nothing measured here).

    Rust float gap (§3a): while rust_float_gap(plan) is non-empty, the (step, "rust") rows of those steps are dropped
    for every P5 variant, so the Director takes the next-best language there.
    today_candidates: languages P5-today may route to (default: every backend with an eligible row, since today's
    dispatch reaches all of them, through pipes where needed).
    today_exclusions (§3c): {backend: reason} from p5_today_exclusions(); those backends leave P5-today's candidate
    set for this chain. The chain always keeps its P5-today setup (Python is never excluded)."""
    gap = rust_float_gap(plan)
    gap_ids = {sid for sid, _job in gap}
    if gap_ids:
        step_ns = {k: v for k, v in step_ns.items() if not (k[1] == "rust" and k[0] in gap_ids)}
    gap_note = ([f"rust excluded at {', '.join(sorted(gap_ids, key=lambda x: int(x[1:])))} "
                 f"({RUST_FLOAT_GAP_MARKER}; PORT_GAP_LOG.md)"] if gap_ids else [])
    out = []
    for host, cands in p5_routing.HOST_CANDIDATES.items():
        g = p5_routing.choose_greedy(plan, step_ns, cands)
        out.append(Setup(plan.spec.id, "P5g", host, tuple(g), "ctypes-sbv" if host == "python" else "cpp-fnptr",
                         [f"predicted {p5_routing.predicted(plan, g, step_ns, crossing, host):.3f} ns"] + gap_note))
        a, pred = p5_routing.choose_dp(plan, step_ns, crossing, host, cands)
        out.append(Setup(plan.spec.id, "P5a", host, tuple(a), "ctypes-sbv" if host == "python" else "cpp-fnptr",
                         [f"predicted {pred:.3f} ns"] + (["P5a chose a pure setup"] if len(set(a)) == 1 else [])
                         + gap_note))
    cands = list(today_candidates or ["python"] + sorted({lg for (_sid, lg) in step_ns if lg != "python"}))
    excl = {lg: why for lg, why in (today_exclusions or {}).items() if why and lg != "python"}
    cands = [lg for lg in cands if lg not in excl]
    if cands[0] != "python":
        cands = ["python"] + [lg for lg in cands if lg != "python"]
    t = p5_routing.choose_greedy(plan, step_ns, cands)
    notes = gap_note + [f"excluded from candidates: {lg} ({why}); P5_TODAY_EXCLUSIONS.md" for lg, why in
                        sorted(excl.items())] + [p5_today.PIN_NOTE]
    # pipe_step_cap=None: the uncapped status-quo baseline (task 2026-12-08-2115; also PIPE_STEP_CAP's default)
    out.append(Setup(plan.spec.id, "P5-today", "python", tuple(t), "registry", notes, pipe_step_cap=None))
    return out


# Backends P5-today can reach through Xylem's registry today AND that bench2 can time in isolation (only those can
# have a step_ns row, so only those can be P5g's choice). C#, F# and Elixir dispatch through the registry but have no
# bench2 harness yet (MIX_PATTERNS: task H), so they are never candidates.
TODAY_BACKENDS = tuple(["python"] + [b for b in LG.EXT if b != "python"])


def p5_today_exclusions(plan: G.ChainPlan, backends=TODAY_BACKENDS) -> dict:
    """{backend: reason} for every backend that can't run a step of this chain through today's dispatch on this
    machine (untimed probe, p5_today.probe). Eligible backends are left out of the dict."""
    res = p5_today.probe(plan, backends, expected_for)
    return {lg: why for lg, why in res.items() if why}


def p5_today_report(results: dict) -> str:
    """P5_TODAY_EXCLUSIONS.md body from {chain id: {backend: reason}}."""
    import platform
    L = ["# P5-today candidate exclusions",
         "",
         "Task 2026-12-08-1230 §3c (Chasen 2026-12-08 12:20-12:25). Every chain keeps its P5-today setup. A backend that",
         "can't run a step of a chain through Xylem's existing dispatch (`backend.load` + `backend.call`, pipes for the",
         "H3 backends) on this machine is removed from P5-today's candidate set for that chain only.",
         "",
         "Probe: `python -m xylem.chains_v2.runner today-probe` (untimed). For each backend with a usable port for a",
         "step, the step is loaded through the registry and called on every case with the Python-truth arguments; the",
         "value must match within the chain tolerance. The first failure excludes that backend for that chain.",
         "A backend with no port for a step is simply not a candidate for that step (not listed as an exclusion).",
         "",
         f"Candidate universe ({len(TODAY_BACKENDS)}): {', '.join(TODAY_BACKENDS)}. C#, F#, Elixir dispatch through the",
         "registry but have no bench2 harness, so they can't have a step time and can't be P5g's choice.",
         "",
         f"P5-today setup: {p5_today.PIN_NOTE}.",
         "",
         f"Machine: {platform.node()} ({platform.system()} {platform.release()}), probed "
         f"{time.strftime('%Y-%m-%d %H:%M')} local time.",
         "",
         "| chain | excluded backends | candidates left |",
         "|---|---|---|"]
    for cid, excl in results.items():
        left = [b for b in TODAY_BACKENDS if b not in excl]
        L.append(f"| {cid} | {', '.join(sorted(excl)) or 'none'} | {len(left)}: {', '.join(left)} |")
    L += ["", "## Reasons", ""]
    for cid, excl in results.items():
        L.append(f"### {cid}")
        if not excl:
            L.append("No exclusions.")
        for lg, why in sorted(excl.items()):
            L.append(f"- **{lg}**: {why.replace('|', '/')}")
        L.append("")
    return "\n".join(L)


def setups_for(plan: G.ChainPlan, patterns=("P1", "P1n", "P2", "P2u", "P3", "P4-mix"), abi: str = "outptr") -> list:
    out = []
    if "P1" in patterns or "P1n" in patterns:
        out += [s for s in p1_setups(plan) if s.pattern in patterns]
    if "P2" in patterns or "P2u" in patterns:
        out += [s for s in p2_setups(plan) if s.pattern in patterns]
    if "P3" in patterns:
        out.append(p3_setup(plan, abi))
    if "P4-mix" in patterns:
        out.append(p4_setup(plan, abi))
    return out


# --------------------------------------------------------------------------------------------------------------
# artifacts, builds


def artifact(setup: Setup, plan: G.ChainPlan, trace: bool = False) -> G.Artifact:
    p = setup.pattern
    if p in ("P1", "P1n"):
        a = p1_pure.generate(plan, setup.host, noinline=p == "P1n", trace=trace)
    elif p in ("P2", "P2u") or (p in ("P5g", "P5a") and setup.host == "python"):
        a = p2_python_host.generate(plan, list(setup.langs), setup.id, unsegmented=p == "P2u", trace=trace)
    elif p in ("P5g", "P5a") and setup.host == "cpp":
        a = p5_routing.cpp_host(plan, list(setup.langs), setup.id, trace=trace)
    elif p == "P5-today":
        a = p5_today.generate(plan, list(setup.langs), setup.id, trace=trace)
    elif p == "P3":
        a = p3_deno_host.generate(plan, list(setup.langs), setup.id, setup.abi.split("-")[-1], trace=trace)
    elif p == "P4-mix":
        a = p4_mix.generate(plan, list(setup.langs), setup.id, setup.abi.split("-")[-1], trace=trace)
    else:
        raise ValueError(p)
    a.notes = list(setup.notes) + a.notes
    return a


def build(a: G.Artifact, harness: str | None = None, build_dir=None, pool: str = D.TIMING_POOL,
          timeout_s: float | None = None) -> D.PipeTarget:
    """Build native segment libraries, then the host harness program; returns an unstarted PipeTarget.
    pool: D.TIMING_POOL (serial, pinned; timing) or D.CORRECTNESS_POOL (unpinned, up to 3 at once; untimed checks).
    timeout_s: harness reply timeout (timed callers pass their D.Config.timeout_s); None = PipeTarget's default."""
    libs = {lg: NS.build(lg, files) for lg, files in a.native}
    sources = {name: NS.substitute(text, libs) for name, text in a.sources.items()}
    t = LG.target(a.backend, sources=sources, fn=a.fn, arity=a.arity, nout=a.nout, harness=harness,
                  build_dir=build_dir, pool=pool, timeout_s=timeout_s)
    if a.extra_flags:
        if a.backend != "typescript" or t.cmd[1] != "run":
            raise ValueError(f"extra runtime flags only supported for the Deno host, not {a.backend}")
        t.cmd = t.cmd[:2] + list(a.extra_flags) + t.cmd[2:]
    t.label = a.setup_id
    return t


def expected_for(plan: G.ChainPlan, labels: list) -> list:
    """Per-case expected values of the given element labels, from the Python truth trace."""
    rows = []
    for c in plan.truth["cases"]:
        vals = {}
        for sid, val, _k in c["trace"]:
            if isinstance(val, list):
                for i, x in enumerate(val):
                    vals[f"{sid}[{i}]"] = float(x)
            else:
                vals[sid] = float(val)
        rows.append([vals[lab] for lab in labels])
    return rows


def first_divergence(labels: list, got: list, want: list, tol: dict) -> str | None:
    for lab, g, w in zip(labels, got, want):
        if not S.within_tolerance([g], [w], tol):
            return lab.split("[")[0]
    return None


def integrity(setup: Setup, plan: G.ChainPlan, trace: bool = True, harness: str | None = None, art=None) -> dict:
    """Build the setup and check every case against Python truth, untimed (probe calls only, no bench2 loop).
    trace=True builds the trace variant, so a failure names the first divergent step.
    An incomplete setup is reported (ok=None, "incomplete": reason) and nothing is built."""
    if setup.incomplete:
        return {"setup": setup.id, "pattern": setup.pattern, "phase": setup.phase, "abi": setup.abi,
                "handoffs": handoffs(setup, plan), "cases": len(plan.spec.cases), "ok": None, "exact_cases": 0,
                "first_divergence": None, "error": None, "notes": list(setup.notes),
                "incomplete": setup.incomplete, "seconds": 0.0}
    a = art or artifact(setup, plan, trace=trace)
    res = {"setup": setup.id, "pattern": setup.pattern, "phase": setup.phase, "abi": setup.abi,
           "handoffs": handoffs(setup, plan), "cases": len(plan.spec.cases), "ok": False, "exact_cases": 0,
           "first_divergence": None, "error": None, "notes": a.notes}
    t0 = time.perf_counter()
    try:
        want = expected_for(plan, a.outputs)
        with build(a, harness=harness, pool=D.CORRECTNESS_POOL) as t:  # untimed check: correctness pool
            t.set_cases(plan.cases())
            got = [t.call(i) for i in range(len(want))]
        bad = []
        for i, (g, w) in enumerate(zip(got, want)):
            if len(g) != len(w):
                bad.append((i, f"width {len(g)} != {len(w)}"))
                continue
            if not S.within_tolerance(g, w, plan.spec.tolerance):
                bad.append((i, first_divergence(a.outputs, g, w, plan.spec.tolerance)))
            if g == w:
                res["exact_cases"] += 1
        res["ok"] = not bad
        if bad:
            res["first_divergence"] = bad[0][1]
            res["failed_cases"] = [i for i, _ in bad]
    except Exception as e:  # noqa: BLE001  (build error, harness error: reported, never raised)
        res["error"] = f"{type(e).__name__}: {str(e)[:1500]}"
    res["seconds"] = round(time.perf_counter() - t0, 2)
    return res


# --------------------------------------------------------------------------------------------------------------
# timing (the driver's loop, gates and baselines)


class IncompleteSetup(RuntimeError):
    """The setup is listed so its gap shows in reports, but it can't be built or timed (Setup.incomplete)."""


def time_setup(setup: Setup, plan: G.ChainPlan, cfg: D.Config | None = None, baseline=None, log=print,
               sweep_id: str = "") -> D.Row:
    """Time one setup with bench2. The host harness's policy applies (P2 is timed by the Python harness, P3/P4 by
    Deno's). Correctness gate = Python truth with the chain's tolerance. `baseline`: the host backend's
    driver.BackendBaseline (floor + canaries) for the floor/canary gates. Incomplete setups raise IncompleteSetup.
    A route over its pipe_step_cap raises PipeStepCapExceeded before anything is built (timing pool only)."""
    if setup.incomplete:
        raise IncompleteSetup(f"{setup.id}: {setup.incomplete}")
    check_pipe_step_cap(setup)
    cfg = cfg or D.Config()
    a = artifact(setup, plan)
    policy = D.POLICY[a.backend]
    with build(a, pool=D.TIMING_POOL, timeout_s=cfg.timeout_s) as t:  # timed: the serial, pinned timing pool
        row = D.measure(t, plan.cases(), policy, cfg, function=setup.id, expected=expected_for(plan, a.outputs),
                        tol=plan.spec.tolerance, log=log)
    row.job, row.sweep_id = plan.spec.id, sweep_id
    row.runtime_version = LG.runtime_version(a.backend)
    if baseline is not None:
        D.apply_baseline(row, baseline, cfg)
    return row


# --------------------------------------------------------------------------------------------------------------
# trivial chains (smoke) and reports


def trivial_chain(job: str = "xylem:math.inc", n: int = 3, cases=(0.0, 5.0, -1.0, -10.0, 0.5, 99.0)) -> S.ChainSpec:
    short = job.split(".")[-1]
    d = {"id": f"T-{short}{n}", "inputs": ["x"], "cases": [{"x": float(x)} for x in cases],
         "steps": [{"id": f"s{i}", "job": job, "args": ["$in.x" if i == 1 else "$prev"]} for i in range(1, n + 1)],
         "output": [f"$s{n}"]}
    return S.parse_spec(d)


def plan_table(chains=None) -> list:
    rows = []
    for cid in chains or S.CHAIN_ORDER:
        plan = G.plan(S.bundled_chains()[cid])
        for st in setups_for(plan):
            lay = "" if st.pattern in ("P1", "P1n") else ";".join(
                f"{sg.lang}:{sg.step_ids[0]}..{sg.step_ids[-1]}({sg.w_in}/{sg.w_out})"
                for _k, sg in G.segment_layout(plan, list(st.langs), st.host, st.pattern == "P2u"))
            if st.incomplete:
                lay = "INCOMPLETE"
            rows.append({"setup": st.id, "phase": st.phase, "abi": st.abi, **handoffs(st, plan), "segments": lay,
                         "notes": "; ".join(st.notes)})
    return rows


def _fmt_table(rows: list) -> str:
    cols = ["setup", "phase", "abi", "H0", "H1", "H2", "H3", "segments", "notes"]
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        out.append("| " + " | ".join(str(r.get(c, "")) for c in cols) + " |")
    return "\n".join(out)


def smoke(out_dir: str, quick: bool = False, log=print) -> dict:
    """inc -> inc -> inc through P1-python, timed by bench2 (full config unless quick), with the Python floor and
    canaries measured first so every gate applies. Writes CSV + report into out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    cfg = D.Config.quick() if quick else D.Config()
    sweep = time.strftime("chain-smoke-%Y%m%d-%H%M%S")
    sp = trivial_chain()
    plan = G.plan(sp)
    setup = Setup(sp.id, "P1", "python", ("python",) * len(plan.steps))
    env = D.environment()
    env.update({"sweep_id": sweep, "target_ms": cfg.target_ms, "runs": cfg.runs})
    log(f"chain {sp.id}: " + " -> ".join(s.job for s in plan.steps) + f"  ({len(plan.spec.cases)} cases)")
    log(f"setup {setup.id}  handoffs {handoffs(setup, plan)}")
    integ = integrity(setup, plan)
    log(f"integrity (untimed, trace build): ok={integ['ok']} exact={integ['exact_cases']}/{integ['cases']} "
        f"error={integ['error']}")
    art = artifact(setup, plan)
    log("generated source (" + next(iter(art.sources)) + "):")
    for line in next(iter(art.sources.values())).splitlines():
        log("    " + line)
    t0 = time.perf_counter()
    base, _rows = D.run_backend("python", None, None, [], cfg, sweep, log=log)
    row = time_setup(setup, plan, cfg, baseline=base, log=log, sweep_id=sweep)
    row.file = "generated:" + next(iter(art.sources))
    wall = time.perf_counter() - t0
    rows = base.rows + [row]
    D.write_csv(rows, os.path.join(out_dir, "chain_smoke_results.csv"))
    with open(os.path.join(out_dir, "CHAIN_SMOKE_REPORT.md"), "w", encoding="utf-8") as f:
        f.write(D.markdown(rows, {"python": base}, env))
    d = D.row_dict(row)
    log("")
    log(f"RESULT {setup.id}: result={row.result} median={row.median_ns:.2f} ns/chain-eval  iqr={row.iqr_ns:.2f}  "
        f"lin={row.linear_ratio}  stable={row.stable_flag}  floor={base.floor_ns:.2f} ({row.floor_flag})  "
        f"checksum_ok={row.checksum_ok}  canary_ok={row.canary_ok}  ranked={d['ranked']}  "
        f"gates_failed={d['gates_failed'] or 'none'}" if row.median_ns is not None else
        f"RESULT {setup.id}: result={row.result} detail={row.detail}")
    log(f"wall time incl. floor/canary fixtures: {wall:.1f} s")
    return {"setup": setup.id, "row": d, "integrity": integ, "env": env, "wall_s": wall}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m xylem.chains_v2.runner")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--chains")
    p = sub.add_parser("integrity")
    p.add_argument("--chains")
    p.add_argument("--patterns", default="P1,P1n,P2,P2u")
    p.add_argument("--abi", default="outptr")
    p.add_argument("--json")
    p = sub.add_parser("today-probe")
    p.add_argument("--chains")
    p.add_argument("--md")
    p.add_argument("--json")
    p = sub.add_parser("smoke")
    p.add_argument("--out", default=os.path.join("build", "chains_v2", "smoke"))
    p.add_argument("--quick", action="store_true")
    a = ap.parse_args(argv)
    chains = a.chains.split(",") if getattr(a, "chains", None) else None
    if chains:
        chains = [next(c for c in S.CHAIN_ORDER if c.startswith(x)) for x in chains]
    if a.cmd == "plan":
        print(_fmt_table(plan_table(chains)))
        return 0
    if a.cmd == "integrity":
        pats = tuple(a.patterns.split(","))
        results = []
        for cid in chains or S.CHAIN_ORDER:
            plan = G.plan(S.bundled_chains()[cid])
            for st in setups_for(plan, pats, a.abi):
                r = integrity(st, plan)
                results.append(r)
                if r.get("incomplete"):
                    print(f"INC  {r['setup']:44s} {r['incomplete']}", flush=True)
                    continue
                print(f"{'OK  ' if r['ok'] else 'FAIL'} {r['setup']:44s} exact {r['exact_cases']}/{r['cases']}  "
                      f"{r['handoffs']}  {r['seconds']:6.1f}s"
                      + (f"  div={r['first_divergence']}" if r['first_divergence'] else "")
                      + (f"  ERR {r['error'][:300]}" if r['error'] else ""), flush=True)
        if a.json:
            with open(a.json, "w", encoding="utf-8") as f:
                json.dump(results, f, indent=1)
        done = [r for r in results if not r.get("incomplete")]
        n_ok = sum(bool(r["ok"]) for r in done)
        n_inc = len(results) - len(done)
        print(f"{n_ok}/{len(done)} setups correct on every case" + (f"; {n_inc} incomplete (not built)" if n_inc else ""))
        return 0 if n_ok == len(done) else 1
    if a.cmd == "today-probe":
        results = {}
        for cid in chains or S.CHAIN_ORDER:
            plan = G.plan(S.bundled_chains()[cid])
            results[cid] = p5_today_exclusions(plan)
            print(f"{cid:18s} excluded: " + (", ".join(f"{lg} ({why[:160]})" for lg, why in
                                                     sorted(results[cid].items())) or "none"), flush=True)
        if a.md:
            with open(a.md, "w", encoding="utf-8") as f:
                f.write(p5_today_report(results) + "\n")
        if a.json:
            with open(a.json, "w", encoding="utf-8") as f:
                json.dump(results, f, indent=1)
        return 0
    if a.cmd == "smoke":
        smoke(a.out, a.quick)
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
