"""P5: the Director's choice (MIX_PATTERNS.md P5). Choice rules + the C++-host build (pair B).

Inputs (phase 1 produces them; nothing here measures):
  step_ns   {(step id, language): ns}  isolated time of each step at the chain's own arguments, only for rows that
            passed every v2 gate (timed, checksum_ok, linear, canary_ok, not at_floor, not unstable).
  crossing  CrossingModel: c(pair, w_in, w_out) from the F0 ladders (CHAIN_DEFINITIONS.md F0), grid w_in {1,2,4,8} x
            w_out {1,2,3}, linear interpolation inside, `extrapolated` flagged outside (never silent).

Rules:
  P5g  each step independently -> its fastest eligible candidate; handoffs ignored. No eligible row -> host.
  P5a  minimum predicted cost over all assignments: sum of step times + sum over segments of c(host->lang, w_in,
       w_out). Exact DP over declaration order: f[b][X] = min over run starts a and previous-run language Y != X of
       f[a-1][Y] + run(a, b, X), where run() prices the steps a..b in X plus, for X != host, the crossing of exactly
       that segment (w_in / w_out from spec.segments on that run). O(n^2 L^2). Runs are maximal (Y != X), so a run
       never pays two crossings for what would be one segment.

Hosts (MIX_PATTERNS.md setup-count table: "P5g + P5a (Python host and C++ host)"):
  python  candidates {python} + in-process natives (pair A, ctypes, H2): build = p2_python_host
  cpp     candidates {cpp} + {rust} (pair B, H1): build = cpp_host() below
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from . import lang_emit as E
from . import native_segments as NS
from .common import Artifact, ChainPlan, host_visible, ports, segment_layout, var
from .. import spec as S

W_IN = (1, 2, 4, 8)
W_OUT = (1, 2, 3)
HOST_CANDIDATES = {"python": ("python", "rust"), "cpp": ("cpp", "rust")}


@dataclass
class CrossingModel:
    """grid: {(host, lang): {(w_in, w_out): ns per crossing (in + out together)}}."""
    grid: dict
    flags: list = field(default_factory=list)

    def cost(self, host: str, lang: str, w_in: int, w_out: int) -> float:
        if lang == host:
            return 0.0
        g = self.grid.get((host, lang))
        if not g:
            return math.inf  # no implemented pair: not a candidate
        wi, wo = w_in, w_out
        if wi > W_IN[-1] or wo > W_OUT[-1] or wi < 0 or wo < 1:
            self.flags.append(f"extrapolated {host}->{lang} w_in={w_in} w_out={w_out}")
            wi, wo = min(max(wi, W_IN[0]), W_IN[-1]), min(max(wo, W_OUT[0]), W_OUT[-1])
        wi = max(wi, W_IN[0])  # a segment reading only literals still pays the w_in=1 call

        def interp1(axis, x):
            for lo, hi in zip(axis, axis[1:]):
                if lo <= x <= hi:
                    return lo, hi, (x - lo) / (hi - lo)
            return axis[-1], axis[-1], 0.0
        i0, i1, ti = interp1(W_IN, wi)
        o0, o1, to = interp1(W_OUT, wo)
        c00, c01, c10, c11 = g[(i0, o0)], g[(i0, o1)], g[(i1, o0)], g[(i1, o1)]
        return (c00 * (1 - ti) * (1 - to) + c10 * ti * (1 - to) + c01 * (1 - ti) * to + c11 * ti * to)


def _step_cost(step_ns, sid, lang, host):
    v = step_ns.get((sid, lang))
    if v is None:
        return 0.0 if lang == host else math.inf  # host fallback for a step without an eligible row: unpriced
    return v


def choose_greedy(plan: ChainPlan, step_ns: dict, candidates) -> list:
    """P5g (and the P5-today choice when `candidates` is every backend): fastest eligible language per step."""
    host = candidates[0]
    out = []
    for s in plan.steps:
        rows = [(step_ns[(s.sid, lg)], lg) for lg in candidates if (s.sid, lg) in step_ns]
        out.append(min(rows)[1] if rows else host)
    return out


def _run_width(plan, a, b, lang, host):
    langs = [lang if a <= i <= b else host for i in range(len(plan.steps))]
    seg = S.segments(plan.spec, langs, host, plan.arity)
    return (seg[0].w_in, seg[0].w_out) if seg else (0, 0)


def choose_dp(plan: ChainPlan, step_ns: dict, crossing: CrossingModel, host: str, candidates) -> tuple:
    """P5a: (assignment, predicted ns). Exact over all assignments of `candidates` to the steps."""
    n = len(plan.steps)
    C = list(candidates)
    run = {}
    for X in C:
        for a in range(n):
            acc = 0.0
            for b in range(a, n):
                acc += _step_cost(step_ns, plan.steps[b].sid, X, host)
                if math.isinf(acc):
                    run[(a, b, X)] = math.inf
                    continue
                cross = 0.0 if X == host else crossing.cost(host, X, *_run_width(plan, a, b, X, host))
                run[(a, b, X)] = acc + cross
    INF = math.inf
    f = [{X: INF for X in C} for _ in range(n)]
    back = [{X: None for X in C} for _ in range(n)]
    for b in range(n):
        for X in C:
            for a in range(b + 1):
                r = run[(a, b, X)]
                if math.isinf(r):
                    continue
                if a == 0:
                    prev, pY = 0.0, None
                else:
                    prev, pY = min(((f[a - 1][Y], Y) for Y in C if Y != X), default=(INF, None))
                if prev + r < f[b][X]:
                    f[b][X], back[b][X] = prev + r, (a, pY)
    best, X = min((f[n - 1][Y], Y) for Y in C)
    if math.isinf(best):
        raise ValueError("no finite assignment")
    langs, b = [None] * n, n - 1
    while b >= 0:
        a, pY = back[b][X]
        for i in range(a, b + 1):
            langs[i] = X
        b, X = a - 1, pY
    return langs, best


def predicted(plan: ChainPlan, step_langs: list, step_ns: dict, crossing: CrossingModel, host: str) -> float:
    """Sum of step times + sum of segment crossings for one assignment (thesis test 3's prediction)."""
    total = sum(_step_cost(step_ns, s.sid, lg, host) for s, lg in zip(plan.steps, step_langs))
    for _k, sg in segment_layout(plan, step_langs, host):
        total += crossing.cost(host, sg.lang, sg.w_in, sg.w_out)
    return total


# --------------------------------------------------------------------------------------------------------------
# C++ host (pair B, H1): host steps are C++ ports in the harness TU; segments in a Rust DLL called through
# function pointers resolved once (LoadLibraryA + GetProcAddress). Both sides are native, C ABI, no cross-language
# inlining (the optimizer wall). Deviation: the design names a Rust *staticlib*; the bench2 C++ build line is one TU
# with no extra link inputs (and the driver is locked), so the Rust side is a DLL. The call is an indirect call
# through a pointer, which is also what a DLL import is.
#
# Portability (task 2026-12-08-1322 fix 2): the loader is behind `#if defined(_WIN32)`. Windows keeps <windows.h> +
# LoadLibraryA/GetProcAddress exactly as before (and <windows.h> still comes first, so the bench2 harness sees
# _WINDOWS_ and takes its QPC branch as before); elsewhere it is <dlfcn.h> + dlopen/dlsym (in libc on glibc >= 2.34;
# older glibc would need -ldl on the driver's build line, which this task doesn't touch).
CPP_HOST_LOADER = [
    "#if defined(_WIN32)",
    "#include <windows.h>",
    "#define XY_DLOPEN(p) ((void *)LoadLibraryA(p))",
    "#define XY_DLSYM(h, s) ((void *)GetProcAddress((HMODULE)(h), (s)))",
    "#else",
    "#include <dlfcn.h>",
    "#define XY_DLOPEN(p) dlopen((p), RTLD_NOW | RTLD_LOCAL)",
    "#define XY_DLSYM(h, s) dlsym((h), (s))",
    "#endif",
]


def cpp_host(plan: ChainPlan, step_langs: list, setup_id: str, trace: bool = False) -> Artifact:
    host = "cpp"
    layout = segment_layout(plan, step_langs, host)
    outs = host_visible(plan, step_langs, host, layout) if trace else list(plan.outputs)
    used = set(plan.used) | set(outs)
    seg_first = {sg.step_ids[0]: (k, sg) for k, sg in layout}
    in_seg = {sid for _k, sg in layout for sid in sg.step_ids}
    native = []
    for lg in dict.fromkeys(sg.lang for _k, sg in layout):
        if lg not in ("rust", "c"):
            raise ValueError(f"C++ host: segments in {lg} not supported (pair B is C++ -> Rust)")
        native.append((lg, NS.library(plan, lg, [(k, sg) for k, sg in layout if sg.lang == lg], "sbv")))

    from .p1_pure import _cpp_unit

    class _Sub:
        steps = [s for s in plan.steps if s.sid not in in_seg]
    pre, ns = _cpp_unit(_Sub, "cpp") if _Sub.steps else ([], {})
    L = [f"// generated by xylem.chains_v2.generators.p5_routing.cpp_host: {setup_id}",
         f"#define XY_ARITY {len(plan.inputs)}", f"#define XY_NOUT {len(outs)}"] + CPP_HOST_LOADER + pre
    for k, sg in layout:
        if sg.w_out > 1:
            L.append(f"struct XySeg{k} {{ {' '.join(f'double f{i};' for i in range(sg.w_out))} }};")
        ret = f"XySeg{k}" if sg.w_out > 1 else "double"
        L.append(f"typedef {ret} (*xy_seg_{k}_t)({', '.join(['double'] * sg.w_in) or 'void'});")
        L.append(f"static xy_seg_{k}_t xy_seg_{k} = nullptr;")
    L.append("static void xy_init() {")
    for lg, _f in native:
        L.append(f'    void *xy_h_{lg} = XY_DLOPEN("@@XY_LIBW_{lg}@@");')
    for k, sg in layout:
        L.append(f'    xy_seg_{k} = (xy_seg_{k}_t)XY_DLSYM(xy_h_{sg.lang}, "xy_seg_{k}");')
    L.append("}")
    L.append('#include "@@XY_HARNESS_PATH@@"')
    L.append("static inline void xy_call(const double *a, double *o) {")
    if layout:
        L.append("    if (__builtin_expect(xy_seg_1 == nullptr, 0)) xy_init();")
    L += [f"    const double {'in_' + n} = a[{k}];" for k, n in enumerate(plan.inputs) if f"in.{n}" in used]
    for s in plan.steps:
        if s.sid in seg_first:
            k, sg = seg_first[s.sid]
            args = ", ".join(var(e) for e in sg.ins)
            if sg.w_out == 1:
                L.append(f"    const double {var(sg.outs[0])} = xy_seg_{k}({args});")
            else:
                L.append(f"    const XySeg{k} xy_r{k} = xy_seg_{k}({args});")
                L += [f"    const double {var(e)} = xy_r{k}.f{i};" for i, e in enumerate(sg.outs)]
        elif s.sid not in in_seg:
            q = f"{ns[ports().path('cpp', s.job)]}::{ports().function('cpp', s.job)}"
            L += ["    " + x for x in E.bind("cpp", s, q, used)]
    L += [f"    o[{k}] = {var(lab)};" for k, lab in enumerate(outs)] + ["}"]
    return Artifact(setup_id + ("+trace" if trace else ""), host, {"glue.cpp": "\n".join(L) + "\n"}, "xy_call",
                    len(plan.inputs), len(outs), outs, native=native,
                    notes=["pair B via DLL + function pointers (see module doc)",
                           f"segments: {[(k, sg.lang, sg.step_ids, sg.w_in, sg.w_out) for k, sg in layout]}"])
