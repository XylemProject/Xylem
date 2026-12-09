"""The sweep: plan -> one runnable artifact per setup -> v2 timing -> results CSV (chain benchmark phase 1;
task 2026-12-08-1625 phase1-measurement-infra).

Inputs
  plan          JSON {"plan_id", "setups": [{chain, pattern, host, langs, abi, notes, incomplete}], "chains": {..}}
                made by `make-plan` (P1/P1n/P2/P2u from the runner; P5g/P5a/P5-today from per-step timings + F0) or by
                hand. "chains" optionally embeds a spec dict for a chain that isn't bundled (tests, smoke).
  step timings  step_timings.csv (per_step_timing.py) -> P5's step_ns; only rows that passed every gate.
  F0            f0_points.csv (f0_ladder.py) -> CrossingModel; prices each segment crossing in the results.

Per setup: incomplete -> listed with result=incomplete (never built); otherwise chains_v2.runner.time_setup() (P-pattern
generator -> build -> correctness gate vs Python truth -> v2 driver in the TIMING pool), with the host backend's floor
+ canaries measured once per session (driver.run_backend) so every gate applies.

Output (results CSV, one row per setup): setup_id, chain_id, pattern, host, backend_mix, measured_ns_median, iqr_ns,
handoff_counts, gate_flags, timestamp, plus result / ranked / gates_failed / crossings ("sI..sJ:host>lang:w_in/w_out:
c_ns[:extrapolated]") / pred_handoff_ns / predicted_ns / stable_flag / linear_ratio / floor / sweep_id / detail.

Resumable: every finished setup is a checkpoint line (checkpoint.py, fsync'd). A crash loses only the setup in flight;
re-running the same command skips what is done. Baselines are re-measured in the resumed session (same-session rule).

Results go where --out points (the workspace). Nothing here commits anything: §B7 (Chasen's review) gates that.

CLI:
  python -m xylem.bench2.sweep make-plan --out plan.json [--chains C1,..] [--patterns P1,P1n,P2,P2u,P5g,P5a,P5-today]
                                         [--step-timings step_timings.csv] [--f0 f0_points.csv] [--today-probe]
  python -m xylem.bench2.sweep run --plan plan.json --out results.csv [--f0 f0_points.csv] [--quick]
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time

from . import driver as D
from .checkpoint import Checkpoint

RESULT_COLUMNS = ["setup_id", "chain_id", "pattern", "host", "backend_mix", "measured_ns_median", "iqr_ns",
                  "handoff_counts", "gate_flags", "timestamp", "result", "ranked", "gates_failed", "stable_flag",
                  "linear_ratio", "checksum_ok", "canary_ok", "floor_ns", "floor_flag", "crossings", "pred_handoff_ns",
                  "predicted_ns", "abi", "loops", "ncases", "runtime_version", "sweep_id", "order_index", "notes",
                  "detail"]
P5_PATTERNS = ("P5g", "P5a", "P5-today")


# --------------------------------------------------------------------------------------------------------------
# plan


def setup_to_dict(st) -> dict:
    return {"chain": st.chain, "pattern": st.pattern, "host": st.host, "langs": list(st.langs), "abi": st.abi,
            "notes": list(st.notes), "incomplete": st.incomplete}


def setup_from_dict(d: dict):
    from ..chains_v2 import runner as R
    return R.Setup(d["chain"], d["pattern"], d["host"], tuple(d["langs"]), d.get("abi", ""), list(d.get("notes", [])),
                   d.get("incomplete", ""))


def make_plan(chains, patterns, step_ns_by_chain: dict | None = None, crossing=None, today_probe: bool = False,
              log=print) -> dict:
    """Plan dict for the bundled chains. P5 patterns need step_ns (per_step_timing.load_step_ns) and a CrossingModel
    (f0_ladder.load_crossing_model). today_probe=True runs the untimed P5-today exclusion probe (correctness pool)."""
    from ..chains_v2 import runner as R
    from ..chains_v2 import spec as S
    from ..chains_v2.generators import common as G
    want_p5 = [p for p in patterns if p in P5_PATTERNS]
    if want_p5 and (step_ns_by_chain is None or crossing is None):
        raise ValueError(f"{want_p5} need --step-timings and --f0")
    bundled = S.bundled_chains()
    setups = []
    for cid in chains:
        plan = G.plan(bundled[cid])
        setups += R.setups_for(plan, tuple(p for p in patterns if p not in P5_PATTERNS))
        if want_p5:
            excl = R.p5_today_exclusions(plan) if (today_probe and "P5-today" in want_p5) else None
            p5 = R.p5_setups(plan, step_ns_by_chain.get(cid, {}), crossing, today_exclusions=excl)
            setups += [s for s in p5 if s.pattern in want_p5]
        log(f"{cid}: {sum(1 for s in setups if s.chain == cid)} setups")
    ids = [s.id for s in setups]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        raise ValueError(f"duplicate setup ids in plan: {dup}")
    return {"plan_id": time.strftime("plan-%Y%m%d-%H%M%S"), "patterns": list(patterns), "chains": {},
            "setups": [setup_to_dict(s) for s in setups]}


def load_plan(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def chain_plans(plan_doc: dict) -> dict:
    """{chain id: ChainPlan} for every chain the plan uses (embedded spec first, else bundled)."""
    from ..chains_v2 import spec as S
    from ..chains_v2.generators import common as G
    bundled = None
    out = {}
    for d in plan_doc["setups"]:
        cid = d["chain"]
        if cid in out:
            continue
        emb = (plan_doc.get("chains") or {}).get(cid)
        if emb is not None:
            out[cid] = G.plan(S.parse_spec(emb))
        else:
            bundled = bundled or S.bundled_chains()
            out[cid] = G.plan(bundled[cid])
    return out


# --------------------------------------------------------------------------------------------------------------
# per setup


def crossings(setup, plan, crossing) -> tuple:
    """(crossings cell, predicted handoff ns or None). Only segment-based mixes (P2/P2u/P5g/P5a) have F0-priced
    crossings; P1 has none; P5-today's pipe calls (H3) have no F0 pair, so they are listed unpriced."""
    from ..chains_v2.generators import common as G
    from . import f0_ladder as F
    if setup.pattern in ("P1", "P1n") or setup.incomplete:
        return "", None
    if setup.pattern == "P5-today":
        calls = [f"{s.sid}:python>{lg}" for s, lg in zip(plan.steps, setup.langs) if lg != "python"]
        return ";".join(calls), None
    cells, total = [], 0.0
    for _k, sg in G.segment_layout(plan, list(setup.langs), setup.host, unsegmented=setup.pattern == "P2u"):
        cell = f"{sg.step_ids[0]}..{sg.step_ids[-1]}:{setup.host}>{sg.lang}:{sg.w_in}/{sg.w_out}"
        if crossing is None:
            cells.append(cell)
            total = None
            continue
        c, extra = F.price(crossing, setup.host, sg.lang, sg.w_in, sg.w_out)
        cells.append(cell + (f":{c:.3f}" if c != float("inf") else ":unpriced") + (":extrapolated" if extra else ""))
        if total is not None:
            total = None if c == float("inf") else total + c
    return ";".join(cells), total


def mix(setup) -> str:
    from ..chains_v2.generators import common as G
    counts: dict = {}
    for lg in setup.langs:
        counts[lg] = counts.get(lg, 0) + 1
    return "+".join(f"{G.SHORT.get(lg, lg)}({n})" for lg, n in counts.items())


def _predicted(setup) -> float | None:
    for n in setup.notes:
        if n.startswith("predicted ") and n.endswith(" ns"):
            try:
                return float(n.split()[1])
            except ValueError:
                return None
    return None


def result_record(setup, plan, row: D.Row | None, crossing, sweep_id: str, order_index: int, detail: str = "",
                  result: str | None = None) -> dict:
    from ..chains_v2 import runner as R
    try:
        h = R.handoffs(setup, plan)
    except Exception:  # noqa: BLE001  (a setup that can't even be laid out still gets its row)
        h = {}
    try:
        cross, pred_h = crossings(setup, plan, crossing)
    except Exception as e:  # noqa: BLE001
        cross, pred_h = f"error: {e}", None
    g = row.gates() if row is not None else {}
    rec = {"setup_id": setup.id, "chain_id": setup.chain, "pattern": setup.pattern, "host": setup.host,
           "backend_mix": mix(setup), "handoff_counts": ";".join(f"{k}={v}" for k, v in sorted(h.items())),
           "crossings": cross, "pred_handoff_ns": pred_h, "predicted_ns": _predicted(setup), "abi": setup.abi,
           "notes": " | ".join(setup.notes), "sweep_id": sweep_id, "order_index": order_index,
           "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "detail": detail}
    if row is None:
        rec.update(result=result or "error", ranked=False, gate_flags="", gates_failed="")
        return rec
    rec.update(measured_ns_median=row.median_ns, iqr_ns=row.iqr_ns, result=result or row.result, ranked=row.ranked,
               gate_flags=";".join(f"{k}={'pass' if v else 'FAIL'}" for k, v in g.items()),
               gates_failed=",".join(k for k, v in g.items() if not v), stable_flag=row.stable_flag,
               linear_ratio=row.linear_ratio, checksum_ok=row.checksum_ok, canary_ok=row.canary_ok,
               floor_ns=row.floor_ns, floor_flag=row.floor_flag, loops=row.loops, ncases=row.ncases,
               runtime_version=row.runtime_version, timestamp=row.timestamp or rec["timestamp"],
               detail=detail or row.detail)
    return rec


def write_results(records: list, path: str):
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=RESULT_COLUMNS)
        w.writeheader()
        for r in records:
            w.writerow({k: D._cell(r.get(k)) for k in RESULT_COLUMNS})
    os.replace(tmp, path)  # the CSV on disk is always whole


# --------------------------------------------------------------------------------------------------------------
# run


def run(plan_doc: dict, out_csv: str, cfg: D.Config | None = None, crossing=None, checkpoint: str | None = None,
        log=print, time_setup=None, baseline_fn=None) -> list:
    """Time every setup of the plan, in plan order, resumably. Returns the result records (plan order).

    time_setup(setup, plan, cfg, baseline, log, sweep_id) -> driver.Row  (default chains_v2.runner.time_setup)
    baseline_fn(host, cfg, sweep_id, log) -> driver.BackendBaseline       (default driver.run_backend fixtures)
    Both are injectable for tests; the defaults use the timing pool only."""
    from ..chains_v2 import runner as R
    cfg = cfg or D.Config()
    if time_setup is None:
        time_setup = R.time_setup
    if baseline_fn is None:
        def baseline_fn(host, cfg_, sid, log_):
            return D.run_backend(host, None, None, [], cfg_, sid, log=log_)[0]
    setups = [setup_from_dict(d) for d in plan_doc["setups"]]
    plans = chain_plans(plan_doc)
    header = {"kind": "sweep", "plan_id": plan_doc.get("plan_id", ""), "setups": [s.id for s in setups],
              "target_ms": cfg.target_ms, "runs": cfg.runs}
    ck = Checkpoint(checkpoint or out_csv + ".checkpoint.jsonl", header)
    sweep_id = time.strftime("sweep-%Y%m%d-%H%M%S")
    done = sum(ck.done(s.id) for s in setups)
    if done:
        log(f"resuming: {done}/{len(setups)} setups already in the checkpoint")
    baselines: dict = {}

    def flush():
        write_results([ck.get(s.id) for s in setups if ck.done(s.id)], out_csv)

    for k, st in enumerate(setups):
        if ck.done(st.id):
            continue
        plan = plans[st.chain]
        log(f"[{k + 1}/{len(setups)}] {st.id}")
        if st.incomplete:
            ck.put(st.id, result_record(st, plan, None, crossing, sweep_id, k, detail=st.incomplete,
                                        result="incomplete"))
            flush()
            continue
        try:
            if st.host not in baselines:
                baselines[st.host] = baseline_fn(st.host, cfg, sweep_id, log)
            row = time_setup(st, plan, cfg, baseline=baselines[st.host], log=log, sweep_id=sweep_id)
            rec = result_record(st, plan, row, crossing, sweep_id, k)
        except KeyboardInterrupt:
            raise
        except Exception as e:  # noqa: BLE001  one setup's failure never stops the sweep
            log(f"{st.id}: ERROR {type(e).__name__}: {str(e)[:300]}")
            rec = result_record(st, plan, None, crossing, sweep_id, k, detail=f"{type(e).__name__}: {str(e)[:500]}")
        ck.put(st.id, rec)
        flush()
    flush()
    return [ck.get(s.id) for s in setups]


# --------------------------------------------------------------------------------------------------------------


def main(argv=None) -> int:
    from ..chains_v2 import spec as S
    from . import f0_ladder as F
    from . import per_step_timing as P
    ap = argparse.ArgumentParser(prog="python -m xylem.bench2.sweep")
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make-plan")
    m.add_argument("--chains", default="")
    m.add_argument("--patterns", default="P1,P1n,P2,P2u,P5g,P5a,P5-today")
    m.add_argument("--step-timings")
    m.add_argument("--f0")
    m.add_argument("--f0-column", default="slope_ns", choices=["slope_ns", "c_calibrated_ns"])
    m.add_argument("--today-probe", action="store_true")
    m.add_argument("--out", required=True)
    r = sub.add_parser("run")
    r.add_argument("--plan", required=True)
    r.add_argument("--out", required=True, help="results CSV (write it to the workspace, not the repo)")
    r.add_argument("--f0")
    r.add_argument("--f0-column", default="slope_ns", choices=["slope_ns", "c_calibrated_ns"])
    r.add_argument("--checkpoint")
    r.add_argument("--quick", action="store_true", help="tests / smoke only: shorter runs, same gates")
    a = ap.parse_args(argv)
    if a.cmd == "make-plan":
        chains = [next(c for c in S.CHAIN_ORDER if c.startswith(x)) for x in a.chains.split(",") if x] or S.CHAIN_ORDER
        step_ns = P.load_step_ns(a.step_timings) if a.step_timings else None
        cross = F.load_crossing_model(a.f0, a.f0_column) if a.f0 else None
        doc = make_plan(chains, tuple(a.patterns.split(",")), step_ns, cross, a.today_probe)
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(doc, f, indent=1)
        print(f"{len(doc['setups'])} setups -> {a.out}")
        return 0
    doc = load_plan(a.plan)
    cross = F.load_crossing_model(a.f0, a.f0_column) if a.f0 else None
    recs = run(doc, a.out, D.Config.quick() if a.quick else D.Config(), cross, a.checkpoint)
    n_rank = sum(1 for x in recs if x.get("ranked") is True)
    print(f"{len(recs)} setups, {n_rank} ranked -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
