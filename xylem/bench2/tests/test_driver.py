"""bench2 driver tests: gates, floors, canaries, statistics, checksums. Standard library only.

    python -m unittest xylem.bench2.tests.test_driver -v

Unit tests drive `measure()` with in-process fake targets whose behaviour is scripted (correct, dropped calls,
hoisted loop, wrong result, NaN), so each gate is shown to fire on exactly the failure it is for.
Integration tests run the real Python harness over the pipe (always) and, with XYLEM_BENCH2_ALL=1, every laptop
backend's harness on the fixtures (slow: builds + runs each toolchain).
"""
import csv
import math
import os
import tempfile
import unittest

from xylem.bench2 import driver as D

CFG = D.Config(target_ms=2.0, runs=5, jit_passes=2000, warm_cap_s=2.0)
N_POL = D.POLICY["c"]
I_POL = D.POLICY["python"]
J_POL = D.POLICY["java"]


class FakeTarget:
    """Scripted harness. ns per call is `cost`; `mode` breaks one thing on purpose."""

    def __init__(self, fn=lambda x: x + 1.0, cost=5.0, mode="ok", policy=N_POL, backend="c", jitter=0.0):
        self.fn, self.cost, self.mode, self.policy, self.backend, self.jitter = fn, cost, mode, policy, backend, jitter
        self.cases, self.calls_timed, self._k = [], 0, 0

    def set_cases(self, cases):
        self.cases = [list(c) for c in cases]

    def call(self, i):
        v = self.fn(*self.cases[i])
        return list(v) if isinstance(v, tuple) else [v]

    def _results(self):
        return [self.call(i) for i in range(len(self.cases))]

    def bench2(self, loops):
        n = len(self.cases)
        res = self._results()
        if self.mode == "drop":  # optimizer dropped every other pass: checksum short
            eff = loops // 2 or 1
        else:
            eff = loops
        self.calls_timed += loops * n
        if self.mode == "hoist":  # time doesn't grow with loops
            ns = int(1e6 + 50 * n)
        else:
            self._k += 1
            wob = 1.0 + (self.jitter * (1 if self._k % 2 else -1))
            ns = int(loops * n * self.cost * wob) + 100
        if self.policy.fold == "float":
            ck = repr(D.expected_float(res, eff)[0])
        elif self.policy.fold == "u32x2":
            ck = str(D.expected_u32x2(res, eff))
        else:
            ck = str(D.expected_u64(res, eff))
        return ns, ck


CASES = [[0.0], [5.0], [-1.0], [0.5]]


class Checksums(unittest.TestCase):
    def test_bits64(self):
        self.assertEqual(D.bits64(1.0), 0x3FF0000000000000)
        self.assertEqual(D.bits64(-0.0), 0x8000000000000000)
        self.assertEqual(D.bits64(-1), 0xFFFFFFFFFFFFFFFF)
        self.assertEqual(D.bits64(True), 1)

    def test_u64_wraps(self):
        r = [[1.0], [2.0]]
        want = (7 * (0x3FF0000000000000 + 0x4000000000000000)) & D.U64
        self.assertEqual(D.expected_u64(r, 7), want)

    def test_u32x2_is_independent_halves(self):
        r = [[1.5], [-2.25]]
        lo = sum(D.bits64(v[0]) & 0xFFFFFFFF for v in r) * 9 & 0xFFFFFFFF
        hi = sum(D.bits64(v[0]) >> 32 for v in r) * 9 & 0xFFFFFFFF
        self.assertEqual(D.expected_u32x2(r, 9), (hi << 32) | lo)

    def test_float_exact_and_closed_form(self):
        r = [[0.1], [0.2]]
        acc = 0.0
        for _ in range(3):
            acc += 0.1
            acc += 0.2
        self.assertEqual(D.expected_float(r, 3)[0], acc)
        big, tol = D.expected_float(r, 10 * D.EXACT_FLOAT_LIMIT)  # closed form beyond the exact limit
        self.assertGreater(tol, 1e-9)  # n adds * 2^-52 > 1e-9 at 4e7 adds
        self.assertAlmostEqual(big, 10 * D.EXACT_FLOAT_LIMIT * 0.30000000000000004, delta=big * tol)

    def test_nan_probe_is_na(self):
        self.assertIsNone(D.checksum_ok(N_POL, [[float("nan")]], 3, "0"))

    def test_parse_float_spellings(self):
        for s, v in (("Infinity", math.inf), ("-inf", -math.inf), ("1.0E10", 1e10), ("-0.0", -0.0)):
            self.assertEqual(D.parse_float(s), v)
        self.assertTrue(math.isnan(D.parse_float("-nan(ind)")))


class Gates(unittest.TestCase):
    def test_correct_target_is_timed_and_linear(self):
        r = D.measure(FakeTarget(), CASES, N_POL, CFG, function="inc")
        self.assertEqual(r.result, "timed", r.detail)
        self.assertIs(r.checksum_ok, True)
        self.assertAlmostEqual(r.linear_ratio, 2.0, delta=0.01)
        self.assertAlmostEqual(r.median_ns, 5.0, delta=0.2)
        self.assertEqual(r.stable_flag, "stable")
        self.assertEqual(r.runs_ns.__len__(), CFG.runs)

    def test_dropped_calls_caught_by_checksum(self):
        r = D.measure(FakeTarget(mode="drop"), CASES, N_POL, CFG)
        self.assertEqual(r.result, "dce_suspect")
        self.assertIs(r.checksum_ok, False)
        self.assertFalse(r.gates()["checksum_ok"])

    def test_hoisted_loop_caught_by_linearity(self):
        r = D.measure(FakeTarget(mode="hoist"), CASES, N_POL, CFG)
        self.assertEqual(r.result, "nonlinear")
        self.assertLess(r.linear_ratio, CFG.lin_lo)
        self.assertFalse(r.gates()["timed"])

    def test_wrong_result_fails_correctness_gate(self):
        r = D.measure(FakeTarget(fn=lambda x: x + 2.0), CASES, N_POL, CFG, expected=[[c[0] + 1.0] for c in CASES])
        self.assertEqual(r.result, "fail")
        self.assertEqual(r.runs_ns, [])  # not timed

    def test_tier_i_float_checksum(self):
        r = D.measure(FakeTarget(policy=I_POL, backend="python"), CASES, I_POL, CFG)
        self.assertEqual(r.result, "timed", r.detail)
        self.assertIs(r.checksum_ok, True)

    def test_u32x2_checksum(self):
        pol = D.POLICY["javascript"]
        r = D.measure(FakeTarget(policy=pol, backend="javascript"), CASES, pol, CFG)
        self.assertIs(r.checksum_ok, True)

    def test_multi_value_results_fold_in_order(self):
        r = D.measure(FakeTarget(fn=lambda x: (x, 2 * x, -x)), CASES, N_POL, CFG)
        self.assertEqual(r.result, "timed")
        self.assertEqual(r.probe[1], [5.0, 10.0, -5.0])

    def test_nonjit_warmup_100_passes(self):
        t = FakeTarget()
        r = D.measure(t, CASES, N_POL, CFG)
        self.assertEqual(r.warmup_iterations, 100 * len(CASES))
        self.assertIsNone(r.warmup_steady)

    def test_jit_warmup_at_least_2000_passes_and_steady(self):
        t = FakeTarget(policy=J_POL, backend="java")
        cfg = D.Config(target_ms=2.0, runs=5, warm_cap_s=5.0)
        cfg_pol = D.Policy("N", "u64", True, 0.0, "t")  # no wall minimum, so the test is fast
        r = D.measure(t, CASES, cfg_pol, cfg)
        self.assertGreaterEqual(r.warmup_iterations, 2000 * len(CASES))
        self.assertIs(r.warmup_steady, True)

    def test_jit_warmup_honours_wall_minimum(self):
        pol = D.Policy("N", "u64", True, 0.3, "t")
        import time as _t
        t0 = _t.perf_counter()
        D.measure(FakeTarget(), CASES, pol, CFG)
        self.assertGreaterEqual(_t.perf_counter() - t0, 0.3)

    def test_iteration_scaling_targets_run_length(self):
        t = FakeTarget(cost=5.0)
        cfg = D.Config(target_ms=20.0, runs=3)
        r = D.measure(t, CASES, N_POL, cfg)
        run_ms = r.loops * len(CASES) * 5.0 / 1e6
        self.assertAlmostEqual(run_ms, 20.0, delta=2.0)
        self.assertGreaterEqual(r.iterations, 10_000)

    def test_slow_function_fewer_iterations(self):
        fast = D.measure(FakeTarget(cost=2.0), CASES, N_POL, CFG)
        slow = D.measure(FakeTarget(cost=20000.0), CASES, N_POL, CFG)
        self.assertGreater(fast.loops, slow.loops * 100)

    def test_stability_flags(self):
        self.assertEqual(D.stability(10.0, 0.5, CFG), "stable")
        self.assertEqual(D.stability(10.0, 2.0, CFG), "noisy")
        self.assertEqual(D.stability(10.0, 25.0, CFG), "unstable")
        noisy = D.measure(FakeTarget(jitter=0.3), CASES, N_POL, CFG)
        self.assertIn(noisy.stable_flag, ("noisy", "unstable"))
        self.assertFalse(noisy.ranked)

    def test_quartiles(self):
        q1, m, q3 = D.quartiles([1, 2, 3, 4, 5])
        self.assertEqual((q1, m, q3), (2, 3, 4))


class FloorsAndCanaries(unittest.TestCase):
    def test_canary_tier_n(self):
        self.assertEqual(D.canary_verdict(N_POL, 1.0, 20.0, CFG), (20.0, True))
        self.assertEqual(D.canary_verdict(N_POL, 1.0, 5.0, CFG), (5.0, False))
        self.assertEqual(D.canary_verdict(N_POL, None, 5.0, CFG), (None, False))

    def test_canary_tier_i_recorded_not_gating(self):
        self.assertEqual(D.canary_verdict(I_POL, 30.0, 300.0, CFG), (10.0, None))

    def _base(self, floor, canary=True):
        return D.BackendBaseline("c", floor, 1.0, 50.0, 50.0, canary, [])

    def test_floor_flag(self):
        row = D.Row("f", "c", result="timed", median_ns=1.5)
        D.apply_baseline(row, self._base(1.0), CFG)
        self.assertEqual(row.floor_flag, "at_floor")
        self.assertFalse(row.ranked)
        row = D.Row("f", "c", result="timed", median_ns=3.0, linear_ratio=2.0, checksum_ok=True, stable_flag="stable")
        D.apply_baseline(row, self._base(1.0), CFG)
        self.assertEqual(row.floor_flag, "above_floor")
        self.assertTrue(row.ranked)

    def test_no_floor_means_unranked(self):
        row = D.Row("f", "c", result="timed", median_ns=3.0, linear_ratio=2.0, checksum_ok=True, stable_flag="stable")
        D.apply_baseline(row, self._base(None), CFG)
        self.assertEqual(row.floor_flag, "no_floor")
        self.assertFalse(row.gates()["not_at_floor"])

    def test_canary_fail_unranks_backend(self):
        row = D.Row("f", "c", result="timed", median_ns=30.0, linear_ratio=2.0, checksum_ok=True,
                    stable_flag="stable")
        D.apply_baseline(row, self._base(1.0, canary=False), CFG)
        self.assertEqual(row.gates()["canary_ok"], False)
        self.assertFalse(row.ranked)

    def test_six_gate_names(self):
        self.assertEqual(set(D.Row("f", "c").gates()),
                         {"timed", "checksum_ok", "linear", "canary_ok", "not_at_floor", "not_unstable"})


class Output(unittest.TestCase):
    def test_csv_spec_columns_first_in_order(self):
        spec = ["function", "backend", "median_ns", "iqr_ns", "iterations", "warmup_iterations", "dce_mitigation_used",
                "stable_flag"]
        self.assertEqual(D.CSV_COLUMNS[:8], spec)
        r = D.measure(FakeTarget(), CASES, N_POL, CFG, function="inc")
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "x.csv")
            D.write_csv([r], p)
            with open(p, encoding="utf-8") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual(rows[0]["result"], "timed")
            self.assertEqual(len(rows[0]["runs_ns"].split(";")), CFG.runs)
            md = D.markdown([r], {}, {"x": 1})
            self.assertIn("| inc | c | timed |", md)


class PythonHarnessPipe(unittest.TestCase):
    """Real pipe protocol against the Python harness (no toolchain needed)."""

    def test_inc_and_fixtures(self):
        from xylem.bench2 import langs
        port = langs.port_path("python", "xylem:math.inc")
        self.assertIsNotNone(port)
        with langs.target("python", port=port, fn=langs.port_function("python", port), arity=1) as t:
            t.set_cases(CASES)
            self.assertEqual(t.call(1), [6.0])
            ns, ck = t.bench2(10)
            self.assertGreater(ns, 0)
            self.assertTrue(D.checksum_ok(I_POL, [[c[0] + 1.0] for c in CASES], 10, ck))
            r = D.measure(t, CASES, I_POL, D.Config.quick(), function="inc",
                          expected=[[c[0] + 1.0] for c in CASES])
            self.assertEqual(r.result, "timed", r.detail)
        with langs.target("python", fixture="heavy", arity=1) as t:
            t.set_cases([[0.5]])
            x = 0.5
            for _ in range(64):
                x = x * 1.0000001 + 0.5
            self.assertEqual(t.call(0), [x])


@unittest.skipUnless(os.environ.get("XYLEM_BENCH2_ALL") == "1", "set XYLEM_BENCH2_ALL=1 to build and run every harness")
class AllHarnesses(unittest.TestCase):
    def test_every_backend_identity_probe_and_checksum(self):
        from xylem.bench2 import langs
        for b in langs.LAPTOP_BACKENDS:
            with self.subTest(backend=b):
                with langs.target(b, fixture="light", arity=1) as t:
                    t.set_cases(CASES)
                    probe = [t.call(i) for i in range(len(CASES))]
                    self.assertEqual(probe, [[c[0] + 1.0] for c in CASES])
                    ns, ck = t.bench2(1000)
                    self.assertTrue(D.checksum_ok(D.POLICY[b], probe, 1000, ck), (b, ck))


if __name__ == "__main__":
    unittest.main()
