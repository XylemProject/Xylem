"""Float support for the Rust approach / wrap_value ports (task 2026-12-08-1226).

  python -m unittest xylem.backends.rust.tests.test_float_glue -v

Calls go through the Rust backend's load/call, the same path hash-dir uses. Three checks per function:
  1. the catalog cases (examples/<name>.rs.cases.json, the integer cases) still pass, with no regression;
  2. float_cases.json: every approach / wrap_value step of the bundled chains, against the chain Python truth;
  3. a grid of inputs compared to the live Python reference (examples/<name>.py), with expectations computed by
     the reference, not hand-written. The grid covers negative spans and steps, fractions, 0.0, -0.0 and +-inf.
Tolerance is 1e-10 absolute, matching the phase-1 spec layer. NaN results: the Rust adapter decodes a NaN return
as None (rust_caller._decode_result), so a Python NaN equals a Rust None here. That's an adapter rule, not a port
difference. Skips when rustc is missing. Builds go to a temp dir, not the repo's build/.
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import math
import os
import shutil
import tempfile
import unittest
from pathlib import Path

from xylem.backends.registry import REGISTRY

HERE = Path(__file__).resolve().parent
EXAMPLES = HERE.parents[3] / "examples"
HAS_RUST = bool(shutil.which("rustc"))
ABS_TOL = 1e-10
FUNCS = ("approach", "wrap_value")

GRID = [-7.5, -2.0, -0.25, -0.0, 0.0, 0.1, 1.0, 3.0, 4.75, 10.0, math.inf, -math.inf]


def _reference(name):
    spec = importlib.util.spec_from_file_location(f"_xylem_ref_{name}", EXAMPLES / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, name)


def _close(got, want) -> bool:
    if want is None or (isinstance(want, float) and math.isnan(want)):
        return got is None or (isinstance(got, float) and math.isnan(got))
    if got is None:
        return False
    if math.isinf(want) or math.isinf(got):
        return got == want
    return abs(float(got) - float(want)) <= ABS_TOL


@unittest.skipUnless(HAS_RUST, "rustc not on PATH")
class RustFloatGlue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._cwd = os.getcwd()
        cls._tmp = tempfile.mkdtemp(prefix="xylem_rs_float_")
        os.chdir(cls._tmp)  # rust_caller builds into <cwd>/build
        cls.backend = REGISTRY.for_language("rust")
        cls.loaded = {n: cls.backend.load(str(EXAMPLES / f"{n}.rs"), f"{n}_rs", 3) for n in FUNCS}
        cls.ref = {n: _reference(n) for n in FUNCS}
        cls.chain = json.loads((HERE / "float_cases.json").read_text(encoding="utf-8"))

    @classmethod
    def tearDownClass(cls):
        os.chdir(cls._cwd)
        shutil.rmtree(cls._tmp, ignore_errors=True)

    def _call(self, name, args):
        return self.backend.call(self.loaded[name], list(args))

    def test_catalog_integer_cases(self):
        for name in FUNCS:
            cases = json.loads((EXAMPLES / f"{name}.rs.cases.json").read_text(encoding="utf-8"))
            for c in cases:
                got = self._call(name, c["args"])
                with self.subTest(name=name, args=c["args"]):
                    self.assertTrue(self.backend.values_equal(got, c["expect"]), (got, c["expect"]))
                    self.assertEqual(got, self.ref[name](*c["args"]))

    def test_chain_float_cases(self):
        for name in FUNCS:
            self.assertTrue(self.chain[name], f"no chain cases for {name}")
            for c in self.chain[name]:
                got = self._call(name, c["args"])
                with self.subTest(name=name, source=c["source"]):
                    self.assertTrue(_close(got, c["expect"]), (got, c["expect"]))
                    self.assertTrue(_close(got, self.ref[name](*c["args"])))

    def test_grid_matches_python_reference(self):
        for name in FUNCS:
            for args in itertools.product(GRID, repeat=3):
                try:
                    want = self.ref[name](*args)
                except (ZeroDivisionError, OverflowError, ValueError) as e:  # the reference raises; nothing to match
                    self.fail(f"reference raised on {args}: {e}")
                got = self._call(name, args)
                with self.subTest(name=name, args=args):
                    self.assertTrue(_close(got, want), (got, want))

    def test_float_inputs_are_not_truncated(self):
        # The old i32 ports truncated these args; the float answers differ from the truncated ones.
        for name, args in (("approach", [0.5, 1.75, 0.25]), ("wrap_value", [5.948049754716169, -5.0, 5.0])):
            want = self.ref[name](*args)
            self.assertNotEqual(want, self.ref[name](*[int(a) for a in args]))
            self.assertTrue(_close(self._call(name, args), want))


if __name__ == "__main__":
    unittest.main()
