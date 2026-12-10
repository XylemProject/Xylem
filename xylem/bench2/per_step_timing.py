"""Per-step isolated timing (chain benchmark phase 1; task 2026-12-08-1625 phase1-measurement-infra).

Design (locked): CHAIN_BENCHMARKING_DESIGN.md §6 "Sum of parts" and MIX_PATTERNS.md P5 inputs, in
handoffs/2026-12-08-0911-xylem-chain-benchmark-design-finalization.

For every (chain, step, backend) with a usable port: the step's isolated time per call **fed the exact arguments step
i sees in the chain** (from the Python truth trace, all K cases, so the same branches are taken). Each one is a
one-step chain built from the chain's own step:

  inputs  one per distinct non-literal argument element of the step (`in.px`, `s3`, `s10[1]` -> a0, a1, ..), cases =
          those elements' values per case from the truth trace; literals stay literals
  steps   s1 = the step's job on those inputs; output = $s1
  truth   recomputed from the catalog's Python function and checked against the chain's trace for that step
          (a mismatch = the isolation is wrong: the row is an error, never timed)

then built by the P1 generator for the backend (same generated code path as P1 setups) and timed by the v2 driver
(warm-up, DCE escape + checksum, iteration scaling, 10 runs, median + IQR, linearity) in the TIMING pool only. The
backend's floor + canaries (driver.run_backend fixtures) are measured once per backend per session (v2 §5; design §6:
same sweep session), so every gate applies.

Gates per row (driver.Row.gates): timed, checksum_ok, linear, canary_ok, not at_floor, not unstable. `eligible` = all
of them = the rows P5 may use (p5_routing: "only for rows that passed every v2 gate"). load_step_ns() reads them back
as {(step id, backend): median ns} per chain.

Resumable: every finished (chain, step, backend) is a checkpoint line (checkpoint.py); a re-run skips them.

CLI:
  python -m xylem.bench2.per_step_timing run --out DIR [--chains C1,C3] [--backends python,c,rust] [--quick]
"""
from __future__ import annotations

import argparse
import csv
import os
import random
import sys
import time

from . import driver as D
from .checkpoint import Checkpoint

COLUMNS = ["chain", "step", "job", "backend", "median_ns", "iqr_ns", "floor_ns", "result", "stable_flag",
           "floor_flag", "checksum_ok", "canary_ok", "linear_ratio", "gate_timed", "gate_checksum_ok", "gate_linear",
           "gate_canary_ok", "gate_not_at_floor", "gate_not_unstable", "eligible", "gates_failed", "loops", "ncases",
           "args", "runtime_version", "sweep_id", "order_index", "timestamp", "detail"]


# --------------------------------------------------------------------------------------------------------------
# isolation


class IsolationError(RuntimeError):
    pass


def _element_values(plan, case_idx: int) -> dict:
    c = plan.truth["cases"][case_idx]
    vals = {f"in.{k}": float(v) for k, v in c["inputs"].items()}
    for sid, val, _k in c["trace"]:
        if isinstance(val, list):
            for i, x in enumerate(val):
                vals[f"{sid}[{i}]"] = float(x)
        else:
            vals[sid] = float(val)
    return vals


def isolated_spec(plan, sid: str):
    """(one-step ChainSpec, arg labels) for step `sid` of a ChainPlan, fed the step's own chain arguments."""
    from ..chains_v2 import spec as S
    step = plan.spec.step(sid)
    sp = next(s for s in plan.steps if s.sid == sid)
    for r in step.args:  # whole-tuple refs: the Python truth passes the tuple, generators spread it; not isolatable 1:1
        if r.kind == "step" and r.index is None and plan.arity.get(r.name, 1) > 1:
            raise IsolationError(f"{sid} passes the whole tuple {r.text}; isolation would change the call shape")
    labels = list(dict.fromkeys(a.label for a in sp.args if a.kind == "var"))
    names = {lab: f"a{k}" for k, lab in enumerate(labels)}
    args = []
    for r in step.args:
        args.append(r.value if r.kind == "lit" else f"$in.{names[r.label()]}")
    cases = []
    for ci in range(len(plan.truth["cases"])):
        v = _element_values(plan, ci)
        cases.append({names[lab]: v[lab] for lab in labels})
    d = {"id": f"{plan.spec.id}.{sid}", "inputs": [names[lab] for lab in labels], "cases": cases,
         "steps": [{"id": "s1", "job": step.job, "args": args}], "output": ["$s1"],
         "tolerance": dict(plan.spec.tolerance)}
    if plan.spec.raw.get("tolerance_reason"):
        d["tolerance_reason"] = plan.spec.raw["tolerance_reason"]
    return S.parse_spec(d), labels


def isolated_plan(plan, sid: str):
    """ChainPlan of the isolated step. Raises IsolationError if its Python truth differs from the chain trace."""
    from ..chains_v2 import spec as S
    from ..chains_v2.generators import common as G
    sp, labels = isolated_spec(plan, sid)
    iplan = G.plan(sp)
    if iplan.truth.get("problems"):
        raise IsolationError(f"{sp.id}: type-rule problems {iplan.truth['problems']}")
    for ci, (got, chain_case) in enumerate(zip(iplan.truth["cases"], plan.truth["cases"])):
        want = next(v for s, v, _k in chain_case["trace"] if s == sid)
        g = got["trace"][0][1]
        flat = lambda v: [float(x) for x in (v if isinstance(v, list) else [v])]  # noqa: E731
        # within the chain's own tolerance: C8's stored truth may differ from this machine's libm at ~1e-13
        if not S.within_tolerance(flat(g), flat(want), plan.spec.tolerance):
            raise IsolationError(f"{sp.id} case {ci}: isolated Python {g!r} != chain trace {want!r}")
    return iplan, labels


# --------------------------------------------------------------------------------------------------------------
# measurement


def backends_for(job: str, backends) -> list:
    from ..chains_v2.generators import common as G
    return [b for b in backends if G.ports().usable(b, job)]


class Session:
    """Per-backend baselines + runtime versions, measured once per session (v2 §5, design §6)."""

    def __init__(self, cfg: D.Config, sweep_id: str, log=print, build_dir=None):
        self.cfg, self.sweep_id, self.log, self.build_dir = cfg, sweep_id, log, build_dir
        self.baselines: dict = {}
        self.versions: dict = {}

    def baseline(self, backend: str) -> D.BackendBaseline:
        if backend not in self.baselines:
            base, _ = D.run_backend(backend, None, None, [], self.cfg, self.sweep_id, log=self.log,
                                    build_dir=self.build_dir)
            self.baselines[backend] = base
        return self.baselines[backend]

    def version(self, backend: str) -> str:
        if backend not in self.versions:
            from . import langs
            self.versions[backend] = langs.runtime_version(backend)
        return self.versions[backend]


def measure_step(plan, sid: str, backend: str, session: Session) -> D.Row:
    """Time one (chain, step, backend) in isolation. Never raises for a build / isolation / harness failure: the row
    carries result=error and the reason."""
    from ..bench2 import langs
    from ..chains_v2 import runner as R
    from ..chains_v2.generators import p1_pure
    label = f"{plan.spec.id}:{sid}"
    gone = langs.missing_runtime(backend)
    if gone:
        return D.Row(function=label, backend=backend, result="error", detail=f"skipped: {gone} not on PATH")
    try:
        iplan, _labels = isolated_plan(plan, sid)
        a = p1_pure.generate(iplan, backend)
        with R.build(a, build_dir=session.build_dir, pool=D.TIMING_POOL,
                     timeout_s=session.cfg.timeout_s) as t:  # timed: the timing pool only
            row = D.measure(t, iplan.cases(), D.POLICY[backend], session.cfg, function=label,
                            expected=iplan.expected(), tol=iplan.spec.tolerance, log=session.log)
    except Exception as e:  # noqa: BLE001
        row = D.Row(function=label, backend=backend, result="error", detail=f"{type(e).__name__}: {str(e)[:500]}")
        session.log(f"{backend:10s} {label}: ERROR {str(e)[:300]}")
        return row
    D.apply_baseline(row, session.baseline(backend), session.cfg)
    row.runtime_version = session.version(backend)
    return row


def row_record(chain: str, sid: str, job: str, args: list, r: D.Row) -> dict:
    g = r.gates()
    return {"chain": chain, "step": sid, "job": job, "backend": r.backend, "median_ns": r.median_ns,
            "iqr_ns": r.iqr_ns, "floor_ns": r.floor_ns, "result": r.result, "stable_flag": r.stable_flag,
            "floor_flag": r.floor_flag, "checksum_ok": r.checksum_ok, "canary_ok": r.canary_ok,
            "linear_ratio": r.linear_ratio, "gate_timed": g["timed"], "gate_checksum_ok": g["checksum_ok"],
            "gate_linear": g["linear"], "gate_canary_ok": g["canary_ok"], "gate_not_at_floor": g["not_at_floor"],
            "gate_not_unstable": g["not_unstable"], "eligible": r.ranked,
            "gates_failed": ",".join(k for k, v in g.items() if not v), "loops": r.loops, "ncases": r.ncases,
            "args": ";".join(args), "runtime_version": r.runtime_version, "sweep_id": r.sweep_id,
            "order_index": r.order_index, "timestamp": r.timestamp or time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "detail": r.detail}


def write_csv(records: list, path: str):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        for r in records:
            w.writerow({k: D._cell(r.get(k)) for k in COLUMNS})


def jobs_for(plans: dict, backends) -> list:
    """[(chain id, step id, backend)] for every step x usable backend, declaration order."""
    out = []
    for cid, plan in plans.items():
        for s in plan.steps:
            out += [(cid, s.sid, b) for b in backends_for(s.job, backends)]
    return out


def run(plans: dict, backends, out_dir: str, cfg: D.Config | None = None, seed: int = 20261208, log=print,
        checkpoint: str | None = None, build_dir=None, measure=measure_step) -> list:
    """Time every (chain, step, backend). plans: {chain id: ChainPlan}. Writes step_timings.csv (+ checkpoint).
    Returns the records (dicts, COLUMNS)."""
    cfg = cfg or D.Config()
    os.makedirs(out_dir, exist_ok=True)
    jobs = jobs_for(plans, backends)
    order = list(jobs)
    random.Random(seed).shuffle(order)  # v2 §6
    header = {"kind": "per_step_timing", "jobs": [list(j) for j in jobs], "seed": seed, "target_ms": cfg.target_ms,
              "runs": cfg.runs}
    ck = Checkpoint(checkpoint or os.path.join(out_dir, "step_timings.checkpoint.jsonl"), header)
    sweep_id = time.strftime("steps-%Y%m%d-%H%M%S")
    session = Session(cfg, sweep_id, log, build_dir)
    out_csv = os.path.join(out_dir, "step_timings.csv")
    skipped = sum(ck.done("|".join(j)) for j in order)
    if skipped:
        log(f"resuming: {skipped}/{len(order)} rows already in the checkpoint")
    for k, (cid, sid, b) in enumerate(order):
        key = "|".join((cid, sid, b))
        if ck.done(key):
            continue
        plan = plans[cid]
        sp = next(s for s in plan.steps if s.sid == sid)
        log(f"[{k + 1}/{len(order)}] {cid} {sid} {sp.job} on {b}")
        r = measure(plan, sid, b, session)
        r.sweep_id, r.order_index = sweep_id, k
        ck.put(key, row_record(cid, sid, sp.job, [a.label or a.text for a in sp.args], r))
        write_csv(_ordered(ck, jobs), out_csv)
    recs = _ordered(ck, jobs)
    write_csv(recs, out_csv)
    return recs


def _ordered(ck: Checkpoint, jobs) -> list:
    return [ck.get("|".join(j)) for j in jobs if ck.done("|".join(j))]


# --------------------------------------------------------------------------------------------------------------
# consumers


def load_records(path: str) -> list:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load_step_ns(path: str, eligible_only: bool = True) -> dict:
    """step_timings.csv -> {chain id: {(step id, backend): median ns}} (P5's step_ns). Only rows that passed every
    gate unless eligible_only=False."""
    out: dict = {}
    for r in load_records(path):
        if eligible_only and r["eligible"] != "True":
            continue
        if r["median_ns"] in ("", "n/a"):
            continue
        out.setdefault(r["chain"], {})[(r["step"], r["backend"])] = float(r["median_ns"])
    return out


# --------------------------------------------------------------------------------------------------------------


def main(argv=None) -> int:
    from ..chains_v2 import spec as S
    from ..chains_v2.generators import common as G
    from ..chains_v2.generators import p1_pure
    ap = argparse.ArgumentParser(prog="python -m xylem.bench2.per_step_timing")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("run", help="isolated per-step timing for every (chain, step, backend) with a port")
    s.add_argument("--chains", default="")
    s.add_argument("--backends", default="")
    s.add_argument("--quick", action="store_true", help="tests / smoke only: shorter runs, same gates")
    s.add_argument("--seed", type=int, default=20261208)
    s.add_argument("--checkpoint")
    s.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    chains = [next(c for c in S.CHAIN_ORDER if c.startswith(x)) for x in a.chains.split(",") if x] or S.CHAIN_ORDER
    bundled = S.bundled_chains()
    plans = {cid: G.plan(bundled[cid]) for cid in chains}
    backends = [b for b in a.backends.split(",") if b] or list(p1_pure.P1_BACKENDS)
    recs = run(plans, backends, a.out, D.Config.quick() if a.quick else D.Config(), a.seed, checkpoint=a.checkpoint)
    n_el = sum(r["eligible"] is True or r["eligible"] == "True" for r in recs)
    print(f"{len(recs)} rows, {n_el} eligible (every gate), written to {os.path.join(a.out, 'step_timings.csv')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
