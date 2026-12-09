"""The sweep (task 2026-12-08-1625 phase1-measurement-infra).

    python -m unittest xylem.bench2.tests.test_sweep -v

Unit tests: plan round trip, resumability (a crash mid-sweep loses nothing already done, the re-run times only what's
left), checkpoint safety (different plan refused, torn last line dropped), crossings column with `extrapolated`.
Smoke test: a real 2-setup x 1-chain sweep (inc -> inc -> inc: P1-python and P1-C) through the timing pool, checking
the CSV columns, then a re-run that must not time anything again.
"""
from __future__ import annotations

import csv
import os
import shutil
import tempfile
import unittest

from xylem.bench2 import driver as D
from xylem.bench2 import f0_ladder as F
from xylem.bench2 import sweep as W
from xylem.bench2.checkpoint import Checkpoint, CheckpointMismatch
from xylem.chains_v2 import runner as R
from xylem.chains_v2.generators import common as G
from xylem.chains_v2.generators.p5_routing import CrossingModel

TRIVIAL = R.trivial_chain()


def tiny_plan(backends=("python", "c")) -> dict:
    return {"plan_id": "test-tiny", "chains": {TRIVIAL.id: TRIVIAL.raw},
            "setups": [W.setup_to_dict(R.Setup(TRIVIAL.id, "P1", b, (b,) * 3)) for b in backends]}


def fake_row(setup, ns=10.0):
    return D.Row(function=setup.id, backend=setup.host, result="timed", median_ns=ns, iqr_ns=0.1,
                 stable_flag="stable", floor_ns=1.0, floor_flag="above_floor", checksum_ok=True, linear_ratio=2.0,
                 canary_ok=True, timestamp="2026-12-08T00:00:00")


def fake_baseline(host, cfg, sid, log):
    return D.BackendBaseline(host, 1.0, 2.0, 40.0, 20.0, True, [])


class Plan(unittest.TestCase):
    def test_setup_round_trip(self):
        st = R.Setup("C2-scalar-short", "P2", "python", ("python", "rust"), "ctypes-sbv", ["n"], "")
        back = W.setup_from_dict(W.setup_to_dict(st))
        self.assertEqual((back.id, back.langs, back.abi, back.notes), (st.id, st.langs, st.abi, st.notes))

    def test_embedded_chain(self):
        plans = W.chain_plans(tiny_plan())
        self.assertEqual(list(plans), [TRIVIAL.id])
        self.assertEqual(len(plans[TRIVIAL.id].steps), 3)

    def test_make_plan_needs_inputs_for_p5(self):
        with self.assertRaises(ValueError):
            W.make_plan(["C2-scalar-short"], ("P1", "P5g"), log=lambda *_: None)

    def test_make_plan_p1_p2(self):
        doc = W.make_plan(["C2-scalar-short"], ("P1", "P2"), log=lambda *_: None)
        pats = {d["pattern"] for d in doc["setups"]}
        self.assertEqual(pats, {"P1", "P2"})


class Resume(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.out = os.path.join(self.d, "results.csv")

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_crash_then_resume(self):
        timed = []

        def crashing(setup, plan, cfg, baseline=None, log=None, sweep_id=""):
            timed.append(setup.id)
            if len(timed) == 2:
                raise KeyboardInterrupt  # the process dies mid-sweep
            return fake_row(setup)

        with self.assertRaises(KeyboardInterrupt):
            W.run(tiny_plan(), self.out, D.Config.quick(), log=lambda *_: None, time_setup=crashing,
                  baseline_fn=fake_baseline)
        with open(self.out, encoding="utf-8", newline="") as f:
            self.assertEqual(len(list(csv.DictReader(f))), 1)  # the first setup is already on disk

        timed.clear()

        def ok(setup, plan, cfg, baseline=None, log=None, sweep_id=""):
            timed.append(setup.id)
            return fake_row(setup, 20.0)
        recs = W.run(tiny_plan(), self.out, D.Config.quick(), log=lambda *_: None, time_setup=ok,
                     baseline_fn=fake_baseline)
        self.assertEqual(timed, [f"{TRIVIAL.id}:P1/c"])  # only the setup that didn't finish
        self.assertEqual([r["measured_ns_median"] for r in recs], [10.0, 20.0])  # first row kept from run 1

    def test_setup_error_does_not_stop_sweep(self):
        def boom(setup, plan, cfg, baseline=None, log=None, sweep_id=""):
            if setup.host == "python":
                raise RuntimeError("build failed")
            return fake_row(setup)
        recs = W.run(tiny_plan(), self.out, D.Config.quick(), log=lambda *_: None, time_setup=boom,
                     baseline_fn=fake_baseline)
        self.assertEqual([r["result"] for r in recs], ["error", "timed"])
        self.assertIn("build failed", recs[0]["detail"])

    def test_incomplete_listed_not_timed(self):
        doc = tiny_plan(("python",))
        doc["setups"][0]["incomplete"] = "incomplete — test gap"
        recs = W.run(doc, self.out, D.Config.quick(), log=lambda *_: None,
                     time_setup=lambda *a, **k: self.fail("must not time"), baseline_fn=fake_baseline)
        self.assertEqual(recs[0]["result"], "incomplete")

    def test_other_plan_refused(self):
        W.run(tiny_plan(("python",)), self.out, D.Config.quick(), log=lambda *_: None,
              time_setup=lambda s, *a, **k: fake_row(s), baseline_fn=fake_baseline)
        with self.assertRaises(CheckpointMismatch):
            W.run(tiny_plan(("python", "c")), self.out, D.Config.quick(), log=lambda *_: None,
                  time_setup=lambda s, *a, **k: fake_row(s), baseline_fn=fake_baseline)

    def test_torn_last_line_dropped(self):
        path = os.path.join(self.d, "ck.jsonl")
        ck = Checkpoint(path, {"h": 1})
        ck.put("a", {"v": 1})
        with open(path, "a", encoding="utf-8") as f:
            f.write('{"key": "b", "val')  # crash mid-write
        ck2 = Checkpoint(path, {"h": 1})
        self.assertEqual(ck2.records, {"a": {"v": 1}})
        ck2.put("b", {"v": 2})
        self.assertEqual(Checkpoint(path, {"h": 1}).records, {"a": {"v": 1}, "b": {"v": 2}})


class Crossings(unittest.TestCase):
    def test_priced_and_extrapolated(self):
        plan = G.plan(R.trivial_chain(n=3))
        grid = {("python", "rust"): {p: 100.0 for p in F.GRID}}
        st = R.Setup(TRIVIAL.id, "P2", "python", ("python", "rust", "rust"), "ctypes-sbv")
        cell, total = W.crossings(st, plan, CrossingModel(grid))
        self.assertEqual(cell, "s2..s3:python>rust:1/1:100.000")
        self.assertEqual(total, 100.0)
        st_u = R.Setup(TRIVIAL.id, "P2u", "python", ("python", "rust", "rust"), "ctypes-sbv")
        self.assertEqual(W.crossings(st_u, plan, CrossingModel(grid))[1], 200.0)  # one crossing per hot step
        wide = R.trivial_chain(n=1)
        self.assertEqual(W.crossings(R.Setup(wide.id, "P1", "python", ("python",)), G.plan(wide), None), ("", None))

    def test_extrapolated_flag(self):
        from xylem.chains_v2 import spec as S
        plan = G.plan(S.bundled_chains()["C3-collision"])
        langs = ["python"] * len(plan.steps)
        langs[2] = "rust"  # s3 ray_circle: 7 floats in
        grid = {("python", "rust"): {p: 1.0 for p in F.GRID}}
        st = R.Setup(plan.spec.id, "P5a", "python", tuple(langs), "ctypes-sbv")
        cell, _ = W.crossings(st, plan, CrossingModel(grid))
        self.assertIn("s3..s3:python>rust:7/1:1.000", cell)
        self.assertNotIn("extrapolated", cell)
        wide = ["rust"] * (len(plan.steps) - 1) + ["python"]  # s1..s13 in Rust: 9 floats in, 4 out
        cell, _ = W.crossings(R.Setup(plan.spec.id, "P5a", "python", tuple(wide), "ctypes-sbv"), plan,
                              CrossingModel(grid))
        self.assertTrue(cell.startswith("s1..s13:python>rust:9/4:"), cell)
        self.assertTrue(cell.endswith(":extrapolated"), cell)


@unittest.skipUnless(shutil.which("gcc"), "P1-C needs gcc")
class SmokeSweep(unittest.TestCase):
    """Real 2-setup x 1-chain sweep, quick config, timing pool."""

    def test_two_setups_one_chain(self):
        d = tempfile.mkdtemp()
        try:
            out = os.path.join(d, "sweep_smoke.csv")
            recs = W.run(tiny_plan(), out, D.Config.quick(), log=lambda *_: None)
            with open(out, encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(list(rows[0].keys()), W.RESULT_COLUMNS)
            self.assertEqual([r["setup_id"] for r in rows], [f"{TRIVIAL.id}:P1/py", f"{TRIVIAL.id}:P1/c"])
            # sub-ns native rows at quick config can legitimately trip the linearity gate: the row is still
            # measured and the gate says so (that is the gate working, not a sweep failure)
            for r in rows:
                self.assertEqual(r["chain_id"], TRIVIAL.id)
                self.assertIn(r["result"], ("timed", "nonlinear"), r)
                self.assertGreater(float(r["measured_ns_median"]), 0)
                self.assertEqual(r["handoff_counts"], "H0=2;H1=0;H2=0;H3=0")
                self.assertEqual(r["gate_flags"].count("="), 6)
                self.assertEqual(r["ranked"] == "True", "FAIL" not in r["gate_flags"])
                self.assertTrue(r["timestamp"])
            self.assertEqual(rows[0]["result"], "timed", rows[0])  # Python at ~90 ns is well clear of the gates
            self.assertEqual(len(recs), 2)
            # resumable: a re-run with the same plan + checkpoint times nothing
            again = W.run(tiny_plan(), out, D.Config.quick(), log=lambda *_: None,
                          time_setup=lambda *a, **k: self.fail("re-timed a finished setup"),
                          baseline_fn=lambda *a, **k: self.fail("re-measured a baseline with nothing to time"))
            self.assertEqual([r["measured_ns_median"] for r in again], [r["measured_ns_median"] for r in recs])
        finally:
            shutil.rmtree(d)


if __name__ == "__main__":
    unittest.main()
