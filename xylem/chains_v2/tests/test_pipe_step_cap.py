"""Per-route pipe_step_cap (task 2026-12-08-2115): P5-today is exempt (None = unlimited); every other route is capped
at 3 cross-process pipe steps in the timing pool. The correctness pool (integrity) is not capped.

    python -m unittest xylem.chains_v2.tests.test_pipe_step_cap
"""
from __future__ import annotations

import shutil
import types
import unittest
from unittest import mock

from xylem.bench2 import driver as D
from xylem.bench2 import sweep as SW
from xylem.chains_v2 import runner as R
from xylem.chains_v2.generators import common as G

HAS_NODE = bool(shutil.which("node"))


def _plan8():
    return G.plan(R.trivial_chain(n=8))


def _routes(plan):
    langs = ("javascript",) * len(plan.steps)  # 8 pipe steps under today's dispatch
    return (R.Setup(plan.spec.id, "P5-today", "python", langs, "registry"),
            R.Setup(plan.spec.id, "P5a", "python", langs, "ctypes-sbv"))


class Defaults(unittest.TestCase):
    def test_route_caps(self):
        p = _plan8()
        today, p5a = _routes(p)
        self.assertIsNone(today.pipe_step_cap)
        self.assertEqual(p5a.pipe_step_cap, 3)
        for pat in ("P1", "P1n", "P2", "P2u", "P5g", "P3", "P4-mix"):
            self.assertEqual(R.Setup("c", pat, "python", ("python",)).pipe_step_cap, R.DEFAULT_PIPE_STEP_CAP, pat)
        self.assertEqual(R.Setup("c", "P5a", "python", ("python",), pipe_step_cap=5).pipe_step_cap, 5)
        self.assertEqual(R.Setup("c", "P5a", "python", ("python",), pipe_step_cap=None).pipe_step_cap, None)

    def test_pipe_steps(self):
        p = _plan8()
        today, p5a = _routes(p)
        self.assertEqual(R.pipe_steps(today), 8)
        self.assertEqual(R.pipe_steps(p5a), 8)
        self.assertEqual(R.pipe_steps(R.Setup("c", "P5-today", "python", ("python", "rust", "c", "zig", "cpp"))), 0)
        self.assertEqual(R.pipe_steps(R.Setup("c", "P5a", "python", ("python", "rust", "rust"))), 0)
        self.assertEqual(R.pipe_steps(R.Setup("c", "P5a", "cpp", ("cpp", "rust"))), 0)
        self.assertEqual(R.pipe_steps(R.Setup("c", "P4-mix", "typescript", ("go", "rust", "typescript"))), 0)

    def test_survives_sweep_plan_round_trip(self):
        p = _plan8()
        for st in _routes(p):
            back = SW.setup_from_dict(SW.setup_to_dict(st))
            self.assertEqual(back.pipe_step_cap, st.pipe_step_cap, st.pattern)

    def test_p5_setups_mark_today_uncapped(self):
        p = _plan8()
        step_ns = {(s.sid, "python"): 50.0 for s in p.steps}
        model = mock.MagicMock()
        with mock.patch.object(R.p5_routing, "choose_dp", return_value=(["python"] * 8, 400.0)), \
                mock.patch.object(R.p5_routing, "predicted", return_value=400.0):
            setups = R.p5_setups(p, step_ns, model)
        caps = {s.pattern: s.pipe_step_cap for s in setups}
        self.assertIsNone(caps["P5-today"])
        self.assertEqual(caps["P5a"], 3)
        self.assertEqual(caps["P5g"], 3)


class TimingPoolEnforcement(unittest.TestCase):
    """The acceptance test: an 8-pipe-step P5-today route completes; the same route as P5a is rejected."""

    def _time(self, setup, plan):
        built = mock.MagicMock()
        built.__enter__.return_value = built
        row = types.SimpleNamespace(result="ok")
        with mock.patch.object(R, "build", return_value=built) as b, \
                mock.patch.object(D, "measure", return_value=row) as m, \
                mock.patch.object(R.LG, "runtime_version", return_value="test"):
            out = R.time_setup(setup, plan, D.Config.quick(), log=lambda *_: None)
        return out, b, m

    def test_p5_today_8_pipe_steps_completes(self):
        p = _plan8()
        today, _ = _routes(p)
        out, b, m = self._time(today, p)
        self.assertEqual(out.result, "ok")
        b.assert_called_once()
        self.assertEqual(b.call_args.kwargs["pool"], D.TIMING_POOL)
        m.assert_called_once()

    def test_p5a_8_pipe_steps_rejected_before_build(self):
        p = _plan8()
        _, p5a = _routes(p)
        with mock.patch.object(R, "build") as b, mock.patch.object(D, "measure") as m:
            with self.assertRaises(R.PipeStepCapExceeded) as cm:
                R.time_setup(p5a, p, D.Config.quick(), log=lambda *_: None)
        self.assertIn("8 pipe steps > pipe_step_cap 3", str(cm.exception))
        self.assertIn("architectural review", str(cm.exception))
        b.assert_not_called()
        m.assert_not_called()

    def test_cap_boundary(self):
        st = R.Setup("c", "P5a", "python", ("javascript",) * 3 + ("python",))
        self.assertEqual(R.check_pipe_step_cap(st), 3)
        with self.assertRaises(R.PipeStepCapExceeded):
            R.check_pipe_step_cap(R.Setup("c", "P5a", "python", ("javascript",) * 4))

    def test_correctness_pool_not_capped(self):
        p = _plan8()
        _, p5a = _routes(p)
        built = mock.MagicMock()
        built.__enter__.return_value = built
        built.call.side_effect = lambda i: [0.0]
        art = types.SimpleNamespace(outputs=list(p.outputs), notes=[])
        with mock.patch.object(R, "build", return_value=built) as b, \
                mock.patch.object(R, "check_pipe_step_cap", wraps=R.check_pipe_step_cap) as chk:
            res = R.integrity(p5a, p, art=art)
        chk.assert_not_called()
        self.assertEqual(b.call_args.kwargs["pool"], D.CORRECTNESS_POOL)
        self.assertIsNone(res["error"])


@unittest.skipUnless(HAS_NODE and G.ports().usable("javascript", "xylem:math.inc"), "node / JS inc port not available")
class RealP5TodayEightPipeSteps(unittest.TestCase):
    """Real timing-pool run: 8 JavaScript pipe steps under P5-today, quick config, no cap rejection."""

    def test_runs(self):
        p = _plan8()
        today, _ = _routes(p)
        row = R.time_setup(today, p, D.Config.quick(), log=lambda *_: None)
        self.assertIsNotNone(row.median_ns, row.detail)
        self.assertTrue(row.checksum_ok)


if __name__ == "__main__":
    unittest.main()
