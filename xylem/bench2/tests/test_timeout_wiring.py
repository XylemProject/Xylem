"""Config.timeout_s reaches the harness (phase 1.5 finding 2, task 2026-12-10-0834 change 2).

Before the fix every PipeTarget was built without timeout_s, so a run's Config(timeout_s=...) was silently dropped and
the harness always used PipeTarget's 600 s default. Nothing here times anything: targets are constructed (python,
load-at-start, no compile) or the build is intercepted before any harness starts.
"""
import tempfile
import unittest
from unittest import mock

from xylem.bench2 import driver as D
from xylem.bench2 import f0_ladder as F
from xylem.bench2 import langs as L
from xylem.bench2 import per_step_timing as PST
from xylem.chains_v2 import runner as R
from xylem.chains_v2 import spec as S
from xylem.chains_v2.generators import common as G
from xylem.chains_v2.generators import p1_pure


class _Stop(Exception):
    pass


class TimeoutWiring(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self._tmp.cleanup()

    def test_target_stores_timeout(self):
        t = L.target("python", fixture="identity", build_dir=self._tmp.name, timeout_s=1234.5)
        self.assertEqual(t.timeout_s, 1234.5)

    def test_target_default_unchanged(self):
        t = L.target("python", fixture="identity", build_dir=self._tmp.name)
        self.assertEqual(t.timeout_s, D.PipeTarget("python", ["x"]).timeout_s)
        self.assertEqual(t.timeout_s, D.Config().timeout_s)  # 600 s either way

    def test_runner_build_passes_timeout(self):
        plan = G.plan(S.bundled_chains()["C7-cheap16"])
        a = p1_pure.generate(plan, "python")
        t = R.build(a, build_dir=self._tmp.name, timeout_s=3600.0)
        self.assertEqual(t.timeout_s, 3600.0)

    def _capture(self):
        seen = []

        def fake(*a, **kw):
            seen.append(kw.get("timeout_s"))
            raise _Stop("intercepted before any harness starts")
        return seen, fake

    def test_time_setup_uses_config_timeout(self):
        plan = G.plan(S.bundled_chains()["C7-cheap16"])
        st = R.Setup(plan.spec.id, "P1", "python", ("python",) * len(plan.steps))
        seen, fake = self._capture()
        with mock.patch.object(R, "build", fake), self.assertRaises(_Stop):
            R.time_setup(st, plan, D.Config(timeout_s=3600.0), log=lambda *_: None)
        self.assertEqual(seen, [3600.0])

    def test_run_backend_uses_config_timeout(self):
        seen, fake = self._capture()
        with mock.patch.object(L, "target", fake):
            D.run_backend("python", None, None, [], D.Config(timeout_s=1800.0), "t", log=lambda *_: None)
        self.assertEqual(seen, [1800.0] * len(D.FIXTURES))

    def test_f0_ladder_uses_config_timeout(self):
        seen, fake = self._capture()
        with mock.patch.object(R, "build", fake):
            row = F.measure_ladder("A", 1, 1, 2, True, D.Config(timeout_s=2400.0), log=lambda *_: None)
        self.assertEqual(seen, [2400.0])
        self.assertEqual(row.result, "error")  # recorded, never raised

    def test_per_step_uses_session_config_timeout(self):
        plan = G.plan(S.bundled_chains()["C7-cheap16"])
        sess = PST.Session(D.Config(timeout_s=900.0), "t", log=lambda *_: None, build_dir=self._tmp.name)
        seen, fake = self._capture()
        with mock.patch.object(R, "build", fake):
            row = PST.measure_step(plan, plan.steps[0].sid, "python", sess)
        self.assertEqual(seen, [900.0])
        self.assertEqual(row.result, "error")


if __name__ == "__main__":
    unittest.main()
