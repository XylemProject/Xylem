"""Per-step isolated timing (task 2026-12-08-1625 phase1-measurement-infra).

    python -m unittest xylem.bench2.tests.test_per_step_timing -v

Unit tests: isolation of every step of the 8 bundled chains reproduces the chain trace; gate flags + eligibility;
step_ns loader; resume. Smoke test: a real timing of a trivial catalog function (xylem:math.inc) on Python through the
timing pool, with the Python floor/canaries, verifying the gate columns.
"""
from __future__ import annotations

import csv
import os
import shutil
import tempfile
import unittest

from xylem.bench2 import driver as D
from xylem.bench2 import per_step_timing as P
from xylem.chains_v2 import runner as R
from xylem.chains_v2 import spec as S
from xylem.chains_v2.generators import common as G


class Isolation(unittest.TestCase):
    def test_every_bundled_step_isolates(self):
        n = 0
        for cid, sp in S.bundled_chains().items():
            plan = G.plan(sp)
            for s in plan.steps:
                ip, labels = P.isolated_plan(plan, s.sid)  # raises on any mismatch with the chain trace
                self.assertEqual(len(ip.steps), 1)
                self.assertEqual(ip.steps[0].job, s.job)
                self.assertEqual(len(ip.cases()), len(plan.spec.cases))
                n += 1
        self.assertEqual(n, 93)

    def test_args_are_the_chain_arguments(self):
        plan = G.plan(S.bundled_chains()["C3-collision"])
        ip, labels = P.isolated_plan(plan, "s11")  # reflect_2d(vx, vy, s10[0], s10[1])
        self.assertEqual(labels, ["in.vx", "in.vy", "s10[0]", "s10[1]"])
        trace0 = dict((sid, v) for sid, v, _k in plan.truth["cases"][0]["trace"])
        self.assertEqual(ip.cases()[0], [50.0, 5.0] + trace0["s10"])
        self.assertEqual(ip.expected()[0], trace0["s11"])

    def test_literals_stay_literal(self):
        sp = S.parse_spec({"id": "T-lit", "inputs": ["x"], "cases": [{"x": 2.0}, {"x": -1.5}],
                           "steps": [{"id": "s1", "job": "xylem:math.inc", "args": ["$in.x"]},
                                     {"id": "s2", "job": "xylem:math.add", "args": ["$s1", 0.25]}],
                           "output": ["$s2"]})
        ip, labels = P.isolated_plan(G.plan(sp), "s2")
        self.assertEqual(labels, ["s1"])
        self.assertEqual(ip.spec.steps[0].args[1].value, 0.25)
        self.assertEqual(ip.expected(), [[3.25], [-0.25]])


def _row(**kw):
    base = dict(function="f", backend="python", result="timed", median_ns=100.0, iqr_ns=1.0, stable_flag="stable",
                floor_ns=10.0, floor_flag="above_floor", checksum_ok=True, linear_ratio=2.0, canary_ok=None)
    base.update(kw)
    return D.Row(**base)


class Gates(unittest.TestCase):
    def test_eligible_needs_every_gate(self):
        self.assertTrue(P.row_record("C", "s1", "j", [], _row())["eligible"])
        for kw, gate in ((dict(floor_flag="at_floor"), "gate_not_at_floor"),
                         (dict(stable_flag="unstable"), "gate_not_unstable"),
                         (dict(canary_ok=False, backend="c"), "gate_canary_ok"),
                         (dict(result="nonlinear"), "gate_timed"),
                         (dict(result="dce_suspect", checksum_ok=False), "gate_checksum_ok")):
            rec = P.row_record("C", "s1", "j", [], _row(**kw))
            self.assertFalse(rec["eligible"], kw)
            self.assertFalse(rec[gate], kw)

    def test_load_step_ns_only_eligible(self):
        d = tempfile.mkdtemp()
        try:
            path = os.path.join(d, "s.csv")
            P.write_csv([P.row_record("C1", "s1", "j", [], _row(backend="python", median_ns=50.0)),
                         P.row_record("C1", "s1", "j", [], _row(backend="c", floor_flag="at_floor", median_ns=1.0)),
                         P.row_record("C2", "s3", "j", [], _row(backend="rust", median_ns=7.5))], path)
            self.assertEqual(P.load_step_ns(path), {"C1": {("s1", "python"): 50.0}, "C2": {("s3", "rust"): 7.5}})
            self.assertEqual(len(P.load_step_ns(path, eligible_only=False)["C1"]), 2)
        finally:
            shutil.rmtree(d)


class Resume(unittest.TestCase):
    def test_resume_skips_done_rows(self):
        plans = {"T-inc3": G.plan(R.trivial_chain())}
        calls = []

        def fake(plan, sid, b, session):
            calls.append((sid, b))
            if len(calls) == 2 and not getattr(fake, "second", False):
                raise KeyboardInterrupt
            return _row(backend=b, function=f"{plan.spec.id}:{sid}")

        d = tempfile.mkdtemp()
        try:
            with self.assertRaises(KeyboardInterrupt):
                P.run(plans, ["python"], d, D.Config.quick(), log=lambda *_: None, measure=fake)
            fake.second = True
            calls.clear()
            recs = P.run(plans, ["python"], d, D.Config.quick(), log=lambda *_: None, measure=fake)
            self.assertEqual(len(calls), 2)  # 3 jobs, 1 already done before the crash
            self.assertEqual([r["step"] for r in recs], ["s1", "s2", "s3"])
        finally:
            shutil.rmtree(d)


class SmokePython(unittest.TestCase):
    """Real isolated timing of xylem:math.inc on Python, quick config, timing pool, with floor + canaries."""

    def test_inc_on_python(self):
        plans = {"T-inc2": G.plan(R.trivial_chain(n=2))}
        d = tempfile.mkdtemp()
        try:
            recs = P.run(plans, ["python"], d, D.Config.quick(), log=lambda *_: None)
            self.assertEqual(len(recs), 2)
            with open(os.path.join(d, "step_timings.csv"), encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(list(rows[0].keys()), P.COLUMNS)
            for r in rows:
                self.assertEqual(r["result"], "timed", r)
                self.assertGreater(float(r["median_ns"]), 0)
                self.assertGreater(float(r["floor_ns"]), 0)  # the Python floor was measured: the floor gate applies
                self.assertIn(r["floor_flag"], ("at_floor", "above_floor"))
                self.assertEqual(r["gate_timed"], "True")
                self.assertEqual(r["gate_canary_ok"], "True")  # Tier I: canary recorded, not gating
                self.assertEqual(r["eligible"] == "True", r["gates_failed"] == "")
        finally:
            shutil.rmtree(d)


if __name__ == "__main__":
    unittest.main()
