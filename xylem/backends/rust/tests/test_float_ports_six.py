"""Float support for the last 6 integer-only Rust ports (task 2026-12-08-1502): abs_value, max_value, min_value,
sign, square, util.clamp.

  python -m unittest xylem.backends.rust.tests.test_float_ports_six -v

Same method as test_float_ports (task 2026-12-08-1240). Calls go through the Rust backend's load/call, the path
hash-dir uses. Checks per function:
  1. the catalog cases (examples/<rs stem>.rs.cases.json and the Python examples/<py stem>.cases.json) still pass;
  2. a float grid against the live Python reference (examples/<py stem>.py), full product, including NaN, +-inf,
     0.0 and -0.0. Expectations come from the reference, never hand-written;
  3. a seeded integer grid against the reference (no regression on integer inputs);
  4. the NaN / -0.0 edge cases where Rust's own f64::abs / max / min / signum / clamp would differ from Python.
Tolerance is 1e-10 absolute. Adapter rule, not a port difference: a NaN return decodes as None
(rust_caller._decode_result), so a Python NaN equals a Rust None. Skips when rustc is missing. Builds go to a temp
dir, not the repo's build/.
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import math
import os
import random
import shutil
import tempfile
import unittest
from pathlib import Path

from xylem.backends.registry import REGISTRY
from xylem.backends.rust.tests.test_float_ports import close

HERE = Path(__file__).resolve().parent
EXAMPLES = HERE.parents[3] / "examples"
HAS_RUST = bool(shutil.which("rustc"))

# Rust file stem (function <stem>_rs), Python stem (file and function), arity.
PORTS = (("abs", "abs_value", 1), ("max", "max_value", 2), ("min", "min_value", 2), ("sign", "sign", 1),
         ("square", "square", 1), ("clamp", "clamp", 3))
NAN = math.nan
GRID = [-1e300, -540.0, -7.5, -2.0, -1.0, -0.25, -0.0, 0.0, 0.1, 1.0, 2.0, 4.75, 360.0, 1e200, math.inf, -math.inf,
        NAN]


def _reference(stem):
    spec = importlib.util.spec_from_file_location(f"_xylem_ref6_{stem}", EXAMPLES / f"{stem}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, stem)


def int_grid(arity, n=400, seed=1502):
    rnd = random.Random(seed + arity)
    return [tuple(rnd.randint(-100000, 100000) for _ in range(arity)) for _ in range(n)]


@unittest.skipUnless(HAS_RUST, "rustc not on PATH")
class RustFloatPortsSix(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._cwd = os.getcwd()
        cls._tmp = tempfile.mkdtemp(prefix="xylem_rs_float6_")
        os.chdir(cls._tmp)  # rust_caller builds into <cwd>/build
        cls.backend = REGISTRY.for_language("rust")
        cls.loaded = {py: cls.backend.load(str(EXAMPLES / f"{rs}.rs"), f"{rs}_rs", a) for rs, py, a in PORTS}
        cls.ref = {py: _reference(py) for _rs, py, _a in PORTS}

    @classmethod
    def tearDownClass(cls):
        os.chdir(cls._cwd)
        shutil.rmtree(cls._tmp, ignore_errors=True)

    def _call(self, py, args):
        return self.backend.call(self.loaded[py], list(args))

    def test_signatures_are_chain_usable(self):
        from xylem.chains_v2.generators.common import PortIndex
        idx = PortIndex(EXAMPLES)
        for job in ("math.abs_value", "math.max_value", "math.min_value", "math.sign", "math.square", "util.clamp"):
            with self.subTest(job=job):
                self.assertIsNone(idx.signature_problem("rust", "xylem:" + job))

    def test_catalog_cases(self):
        for rs, py, _a in PORTS:
            for cases_file in (f"{rs}.rs.cases.json", f"{py}.cases.json"):
                for c in json.loads((EXAMPLES / cases_file).read_text(encoding="utf-8")):
                    got = self._call(py, c["args"])
                    with self.subTest(py=py, file=cases_file, args=c["args"]):
                        self.assertTrue(self.backend.values_equal(got, c["expect"]), (got, c["expect"]))

    def test_float_grid_matches_python_reference(self):
        for _rs, py, arity in PORTS:
            n = bad = 0
            first = None
            for args in itertools.product(GRID, repeat=arity):
                n += 1
                want, got = self.ref[py](*args), self._call(py, args)
                if not close(got, want):
                    bad += 1
                    first = first or (args, got, want)
            with self.subTest(py=py):
                self.assertEqual(bad, 0, f"{bad}/{n} differ; first {first}")

    def test_integer_grid_matches_python_reference(self):
        for _rs, py, arity in PORTS:
            bad = [(a, self._call(py, a), self.ref[py](*a)) for a in int_grid(arity)
                   if self._call(py, a) != self.ref[py](*a)]
            with self.subTest(py=py):
                self.assertEqual(bad, [], bad[:3])

    def test_float_inputs_are_not_truncated(self):
        # The old i32 ports truncated these args (square also overflowed i32); Python's answers differ.
        for py, args in (("abs_value", [-2.5]), ("max_value", [2.25, 2.5]), ("min_value", [2.5, 2.25]),
                         ("sign", [0.5]), ("square", [1.5]), ("square", [50000.0]), ("clamp", [0.5, 0.25, 0.75])):
            want = self.ref[py](*args)
            with self.subTest(py=py, args=args):
                self.assertTrue(close(self._call(py, args), want), (self._call(py, args), want))

    def test_nan_and_negative_zero_follow_python(self):
        # Where Rust's built-ins differ from the Python reference; the ports follow Python.
        for py, args, want in (("sign", [-0.0], 0), ("sign", [NAN], 0),          # f64::signum: -1.0, NaN
                               ("max_value", [NAN, 3.0], 3), ("max_value", [3.0, NAN], None),  # f64::max: 3, 3
                               ("min_value", [NAN, 3.0], 3), ("min_value", [3.0, NAN], None),  # f64::min: 3, 3
                               ("clamp", [NAN, 0.0, 1.0], None),               # f64::clamp: NaN
                               ("clamp", [5.0, NAN, 1.0], 1), ("clamp", [5.0, 0.0, NAN], 5),  # f64::clamp: panics
                               ("clamp", [5.0, 10.0, 0.0], 10),                # f64::clamp: panics (min > max)
                               ("abs_value", [NAN], None)):
            ref = self.ref[py](*args)
            self.assertTrue(close(ref, want), (py, args, ref, want))  # the expectation is Python's
            with self.subTest(py=py, args=args):
                self.assertTrue(close(self._call(py, args), want), (self._call(py, args), want))
        got = self.backend.call(self.loaded["abs_value"], [-0.0])
        self.assertEqual(got, 0)  # Python gives -0.0 (== 0); the adapter decodes integral floats as int


if __name__ == "__main__":
    unittest.main()
