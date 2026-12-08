"""Float support for the 13 remaining integer-only Rust ports, plus approx_equal as a control (task 2026-12-08-1240).

  python -m unittest xylem.backends.rust.tests.test_float_ports -v

Same method as test_float_glue (task 2026-12-08-1226). Calls go through the Rust backend's load/call, the path
hash-dir uses. Checks per function:
  1. the catalog cases (examples/<stem>.rs.cases.json and the Python examples/<stem>.cases.json) still pass;
  2. an input grid against the live Python reference (examples/<stem>.py). Expectations come from the reference,
     never hand-written. The grid covers negatives, fractions, 0.0, -0.0, multiples of 180/360 and +-inf.
     Arity <= 3 takes the full product; higher arities a fixed product of a smaller grid, plus seeded samples.
  3. float inputs that the old i32 ports truncated now give the Python answer.
Tolerance is 1e-10 absolute (the phase-1 spec layer's). Adapter rules, not port differences: a NaN return decodes as
None (rust_caller._decode_result), so a Python NaN equals a Rust None. Where Python raises ZeroDivisionError
(mod / ceil_to with a zero divisor, remap with in_max == in_min) the port returns NaN, so the expected value is None.
Skips when rustc is missing. Builds go to a temp dir, not the repo's build/.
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

HERE = Path(__file__).resolve().parent
EXAMPLES = HERE.parents[3] / "examples"
HAS_RUST = bool(shutil.which("rustc"))
ABS_TOL = 1e-10

# stem (file name and Python function), Rust function, arity. approx_equal is unchanged (already f64 in, its i32 is
# the optional-bool return code); it is here as a control.
PORTS = (
    ("angle_diff_deg", 2), ("atan2_deg", 2), ("ceil_to", 2), ("clamp_angle", 3), ("even", 1), ("hypot4", 4),
    ("map_range", 5), ("mod", 2), ("odd", 1), ("remap", 5), ("shortest_arc_deg", 2), ("wrap_180", 1),
    ("aabb_overlap", 8), ("approx_equal", 3),
)
GRID = [-540.0, -190.0, -180.0, -7.5, -2.0, -0.25, -0.0, 0.0, 0.1, 1.0, 2.0, 3.0, 4.75, 180.0, 190.0, 360.0,
        725.5, math.inf, -math.inf]
SMALL = [-180.0, -2.5, -0.0, 0.0, 1.0, 3.0, 190.0, math.inf]
SAMPLE = [-1000.0, -360.0, -180.0, -90.0, -2.0, -1.5, -0.0, 0.0, 0.5, 1.0, 2.0, 7.0, 90.0, 179.999, 180.0, 359.0,
          360.0, 1e9, math.inf, -math.inf, math.nan]


def _reference(stem):
    spec = importlib.util.spec_from_file_location(f"_xylem_ref_{stem}", EXAMPLES / f"{stem}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, stem)


def expected(ref, args):
    """The Python reference's answer; ZeroDivisionError -> None (the port's NaN)."""
    try:
        return ref(*args)
    except ZeroDivisionError:
        return None


def close(got, want) -> bool:
    if isinstance(want, bool) or isinstance(got, bool):
        return type(got) is type(want) and got == want
    if want is None or (isinstance(want, float) and math.isnan(want)):
        return got is None or (isinstance(got, float) and math.isnan(got))
    if got is None:
        return False
    if math.isinf(want) or math.isinf(got):
        return got == want
    return abs(float(got) - float(want)) <= ABS_TOL


def grid(arity, seed=20261208):
    if arity <= 3:
        yield from itertools.product(GRID, repeat=arity)
        return
    yield from itertools.product(SMALL, repeat=min(arity, 5)) if arity <= 5 else ()
    rnd = random.Random(seed + arity)
    for _ in range(3000):
        yield tuple(rnd.choice(SAMPLE) if rnd.random() < 0.7 else rnd.uniform(-400, 400) for _ in range(arity))


@unittest.skipUnless(HAS_RUST, "rustc not on PATH")
class RustFloatPorts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._cwd = os.getcwd()
        cls._tmp = tempfile.mkdtemp(prefix="xylem_rs_float14_")
        os.chdir(cls._tmp)  # rust_caller builds into <cwd>/build
        cls.backend = REGISTRY.for_language("rust")
        cls.loaded = {s: cls.backend.load(str(EXAMPLES / f"{s}.rs"), f"{s}_rs", a) for s, a in PORTS}
        cls.ref = {s: _reference(s) for s, _a in PORTS}

    @classmethod
    def tearDownClass(cls):
        os.chdir(cls._cwd)
        shutil.rmtree(cls._tmp, ignore_errors=True)

    def _call(self, stem, args):
        return self.backend.call(self.loaded[stem], list(args))

    def test_catalog_cases(self):
        for stem, _a in PORTS:
            for cases_file in (f"{stem}.rs.cases.json", f"{stem}.cases.json"):
                for c in json.loads((EXAMPLES / cases_file).read_text(encoding="utf-8")):
                    got = self._call(stem, c["args"])
                    with self.subTest(stem=stem, file=cases_file, args=c["args"]):
                        self.assertTrue(self.backend.values_equal(got, c["expect"]), (got, c["expect"]))

    def test_grid_matches_python_reference(self):
        for stem, arity in PORTS:
            n = bad = 0
            first = None
            for args in grid(arity):
                n += 1
                want = expected(self.ref[stem], args)
                got = self._call(stem, args)
                if not close(got, want):
                    bad += 1
                    first = first or (args, got, want)
            with self.subTest(stem=stem):
                self.assertEqual(bad, 0, f"{bad}/{n} differ; first {first}")

    def test_float_inputs_are_not_truncated(self):
        # The old i32 ports truncated these args (or their result); the Python answers differ from the truncated ones.
        for stem, args in (("angle_diff_deg", [10.5, 20.25]), ("atan2_deg", [1.5, 2.0]), ("ceil_to", [7.5, 2.5]),
                           ("clamp_angle", [45.5, 0.0, 90.25]), ("even", [2.5]), ("hypot4", [1.0, 1.0, 1.0, 0.5]),
                           ("map_range", [2.5, 0.0, 10.0, 0.0, 1.0]), ("mod", [7.5, 2.0]), ("odd", [4.5]),
                           ("remap", [1.5, 0.0, 3.0, 0.0, 1.0]), ("shortest_arc_deg", [0.5, 190.25]),
                           ("wrap_180", [190.5]), ("aabb_overlap", [0.0, 0.0, 1.5, 1.5, 1.25, 1.25, 1.0, 1.0])):
            want = self.ref[stem](*args)
            self.assertNotEqual(want, self.ref[stem](*[int(a) for a in args]), stem)
            with self.subTest(stem=stem):
                self.assertTrue(close(self._call(stem, args), want), (self._call(stem, args), want))

    def test_zero_divisor_is_none(self):
        for stem, args in (("mod", [5.0, 0.0]), ("ceil_to", [5.0, 0.0]), ("remap", [1.0, 2.0, 2.0, 0.0, 1.0])):
            self.assertIsNone(expected(self.ref[stem], args))
            self.assertIsNone(self._call(stem, args), stem)


if __name__ == "__main__":
    unittest.main()
