"""Sabotage fixtures for §B6 (PHASE_1_EXIT_CHECKLIST.md): three deliberately broken inputs, each with a known
failure signature (fixtures.json) that the spec layer or the bench2 gates must produce.

  broken_struct   host-side struct layout wrong (ctypes fields swapped) -> integrity fails, first divergence s1;
                  the driver's correctness gate returns `fail` (never timed)
  dropped_escape  C harness whose results are unobservable -> calls deleted -> checksum gate: `dce_suspect`
                  (control: the real harness on the same setup is timed, linear, ranked)
  forward_ref     spec with a forward ref -> SpecError {forward_ref}, nothing generated or built

  python -m xylem.chains_v2.sabotage_fixtures      run all three, print signature vs expectation, exit 1 on a miss
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fixtures() -> dict:
    with open(HERE / "fixtures.json", encoding="utf-8") as f:
        return json.load(f)


def break_struct(art, segment: int, field_order: list):
    """Rewrite the host's ctypes Structure of `segment` with its fields in `field_order` (P2 artifacts)."""
    name = next(iter(art.sources))
    text = art.sources[name]
    pat = re.compile(rf"(class _XySeg{segment}\(_xy_ct\.Structure\):\n    _fields_ = \[)([^\]]*)(\])")
    m = pat.search(text)
    if not m:
        raise ValueError(f"segment {segment} has no struct return in {art.setup_id}")
    fields = re.findall(r'\("f\d+", _xy_D\)', m.group(2))
    if len(fields) != len(field_order):
        raise ValueError(f"segment {segment} returns {len(fields)} fields, order has {len(field_order)}")
    new = ", ".join(fields[i] for i in field_order)
    art.sources = dict(art.sources)
    art.sources[name] = text[:m.start(2)] + new + text[m.end(2):]
    art.setup_id += "+SABOTAGE-broken-struct"
    return art


def run_broken_struct(fx: dict, cfg=None) -> dict:
    from .. import runner as R
    from .. import spec as S
    from ..generators import common as G
    from ...bench2 import driver as D
    plan = G.plan(S.bundled_chains()[fx["chain"]])
    st = next(s for s in R.p2_setups(plan) if s.pattern == fx["pattern"])
    art = break_struct(R.artifact(st, plan, trace=True), fx["segment"], fx["field_order"])
    integ = R.integrity(st, plan, art=art)
    art2 = break_struct(R.artifact(st, plan, trace=False), fx["segment"], fx["field_order"])
    with R.build(art2) as t:
        row = D.measure(t, plan.cases(), D.POLICY[art2.backend], cfg or D.Config.quick(), function=art2.setup_id,
                        expected=R.expected_for(plan, art2.outputs), tol=plan.spec.tolerance)
    return {"integrity_ok": integ["ok"], "first_divergence": integ["first_divergence"], "integrity_error":
            integ["error"], "driver_result": row.result, "driver_detail": row.detail, "ranked": row.ranked,
            "setup": art2.setup_id}


def run_dropped_escape(fx: dict, cfg=None) -> dict:
    from .. import runner as R
    from .. import spec as S
    from ..generators import common as G
    from ...bench2 import driver as D
    cfg = cfg or D.Config.quick()
    plan = G.plan(S.bundled_chains()[fx["chain"]])
    st = R.Setup(plan.spec.id, fx["pattern"], fx["backend"], (fx["backend"],) * len(plan.steps))
    base, _ = D.run_backend(fx["backend"], None, None, [], cfg, "sabotage", log=lambda *_: None)
    out = {}
    for tag, harness in (("control", None), ("sabotage", str(HERE / fx["harness"]))):
        art = R.artifact(st, plan)
        with R.build(art, harness=harness) as t:
            row = D.measure(t, plan.cases(), D.POLICY[art.backend], cfg, function=st.id + f"+{tag}",
                            expected=R.expected_for(plan, art.outputs), tol=plan.spec.tolerance)
        D.apply_baseline(row, base, cfg)
        out[tag] = row
    s, c = out["sabotage"], out["control"]
    return {"driver_result": s.result, "checksum_ok": s.checksum_ok, "ranked": s.ranked, "detail": s.detail,
            "gates_failed": [k for k, v in s.gates().items() if not v], "control_result": c.result,
            "control_ranked": c.ranked, "control_median_ns": c.median_ns, "control_linear": c.linear_ratio,
            "setup": st.id}


def run_forward_ref(fx: dict, cfg=None) -> dict:
    from .. import spec as S
    from ..generators import common as G
    try:
        sp = S.load_spec(HERE / fx["spec"])
        G.plan(sp)
        return {"rejected": False, "codes": [], "built": False}
    except S.SpecError as e:
        return {"rejected": True, "codes": sorted(e.codes), "built": False, "message": str(e)}


RUNNERS = {"broken_struct": run_broken_struct, "dropped_escape": run_dropped_escape, "forward_ref": run_forward_ref}


def check(name: str, got: dict, expect: dict) -> list:
    """Keys of `expect` that `got` doesn't match (empty = signature reproduced)."""
    return [k for k, v in expect.items() if got.get(k) != v]


def run_all(cfg=None, log=print) -> dict:
    res = {}
    for name, fx in fixtures().items():
        got = RUNNERS[name](fx, cfg)
        miss = check(name, got, fx["expect"])
        res[name] = {"got": got, "expect": fx["expect"], "mismatch": miss}
        log(f"{'CAUGHT ' if not miss else 'MISSED '} {name:15s} expect {fx['expect']}")
        log(f"        got {got}")
    return res


if __name__ == "__main__":
    r = run_all()
    sys.exit(0 if all(not v["mismatch"] for v in r.values()) else 1)
