"""Optional runtimes (task 2026-12-08-1534 julia-optional-fix): a bench2 run that doesn't use Julia (or any other
optional language) must not need it installed; a run that asks for a missing one lists it as skipped, not crash.

PATH is replaced by an empty directory for these tests, so no optional runtime (julia, lua, node, deno, ...) can be
found, whatever this machine has installed. Python runs on sys.executable and needs nothing from PATH.
"""
import csv
import os
import tempfile
import unittest
from unittest import mock

from xylem.bench2 import driver as D
from xylem.bench2 import langs as L


class NoOptionalRuntimes(unittest.TestCase):
    def setUp(self):
        self._empty = tempfile.TemporaryDirectory()
        self._env = mock.patch.dict(os.environ, {"PATH": self._empty.name})
        self._env.start()

    def tearDown(self):
        self._env.stop()
        self._empty.cleanup()

    def test_julia_not_found(self):
        self.assertEqual(L.missing_runtime("julia"), "julia")
        with self.assertRaises(RuntimeError):
            L.launcher("julia")
        self.assertIsNone(L.missing_runtime("python"))

    def test_python_target_needs_no_other_runtime(self):
        # Before the fix, target() looked up every load-at-start runtime (lua, ruby, ..., julia) for any of them.
        t = L.target("python", fixture="identity")
        with t:
            t.set_cases([[0.5], [2.0]])
            self.assertEqual(t.call(1), [2.0])

    def test_run_without_julia_completes(self):
        with tempfile.TemporaryDirectory() as out:
            bl, rows, all_rows, _ = D.smoke(["python"], D.Config.quick(), out)
            self.assertEqual(sorted(bl), ["python"])
            self.assertTrue(rows and all(r.result == "timed" for r in rows), [(r.function, r.detail) for r in rows])
            self.assertTrue(os.path.isfile(os.path.join(out, "bench_v2_results.csv")))

    def test_missing_julia_is_skipped_and_documented(self):
        with tempfile.TemporaryDirectory() as out:
            bl, rows, all_rows, log = D.smoke(["python", "julia"], D.Config.quick(), out)
            jl = [r for r in all_rows if r.backend == "julia"]
            self.assertTrue(jl)
            self.assertTrue(all(r.result == "error" and r.detail == "skipped: julia not on PATH" for r in jl))
            self.assertIsNone(bl["julia"].floor_ns)
            self.assertTrue(any("skipped: julia not on PATH" in x for x in log))
            py = [r for r in rows if r.backend == "python"]
            self.assertTrue(py and all(r.result == "timed" for r in py))
            with open(os.path.join(out, "bench_v2_results.csv"), encoding="utf-8") as f:
                details = [r["detail"] for r in csv.DictReader(f) if r["backend"] == "julia"]
            self.assertEqual(set(details), {"skipped: julia not on PATH"})


if __name__ == "__main__":
    unittest.main()
