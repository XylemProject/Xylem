"""Cmix-mixed20 (task 2026-12-10-0834 change 3): the mixed-winner chain's spec and Python truth. Standard library only.

    python -m unittest xylem.chains_v2.tests.test_cmix -v

Cmix is NOT in spec.CHAIN_ORDER: the locked 8-chain set, its truth file and the phase-1 tooling are unchanged. Its
Python truth (outputs + full per-step trace) lives in the chain file itself. Same check as the bundled chains: each
case recomputed with the catalog's Python references must match the stored truth bit-for-bit, or (libm, as for C8)
within the chain's own named tolerance. No timing; backend builds are not part of this unit test (the handoff's
scratch check runs runner.integrity on the P1 setups).
"""
import json
import math
import unittest

from xylem.chains_v2 import spec as S
from xylem.chains_v2.generators import common as G

PATH = S.CHAINS_DIR / "Cmix-mixed20.chain.json"
RAW = json.loads(PATH.read_text(encoding="utf-8"))
SPEC = S.load_spec(PATH)
CATALOG = S.PythonCatalog()


def _match(spec, got, want):
    """Exact, or within the chain's tolerance on every trace value and the output (truth_match's rule, which
    applies its tolerance branch only to the locked LIBM_TOLERANT_CHAINS tuple)."""
    if S.canonical(got) == S.canonical(want):
        return "exact"
    if S.canonical(got["inputs"]) != S.canonical(want["inputs"]) or len(got["trace"]) != len(want["trace"]):
        return None
    for (gs, gv, gk), (ws, wv, wk) in zip(got["trace"], want["trace"]):
        f = (lambda v: list(v) if isinstance(v, (list, tuple)) else [v])
        if gs != ws or gk != wk or not S.within_tolerance(f(gv), f(wv), spec.tolerance):
            return None
    return "tolerance" if S.within_tolerance(got["output"], want["output"], spec.tolerance) else None


class CmixSpec(unittest.TestCase):
    def test_shape(self):
        self.assertEqual(SPEC.id, "Cmix-mixed20")
        self.assertTrue(16 <= len(SPEC.steps) <= 24)
        self.assertNotIn(SPEC.id, S.CHAIN_ORDER)
        self.assertEqual(len(SPEC.cases), 4)
        t = S.derive_topology(SPEC)
        self.assertEqual((t.kind, t.critical_path, t.non_adjacent), ("dag", 20, ["s17<-s7[1]"]))

    def test_declared_winners_shift_at_least_three_times(self):
        w = RAW["expected_step_winners"]
        self.assertEqual(len(w), len(SPEC.steps))
        shifts = sum(1 for a, b in zip(w, w[1:]) if a != b)
        self.assertEqual(shifts, RAW["expected_winner_shifts"])
        self.assertGreaterEqual(shifts, 3)
        self.assertGreater(len(set(w)), 1)  # no single language is the expected winner everywhere

    def test_truth_matches_python_reference(self):
        want = RAW["python_truth_trace"]
        self.assertEqual(len(want), len(SPEC.cases))
        for n, case in enumerate(SPEC.cases):
            got = S.evaluate_case(SPEC, case, lambda s, a: CATALOG.function(s.job)(*a))
            self.assertEqual(got.pop("problems"), [], "type rule")
            self.assertIsNotNone(_match(SPEC, got, want[n]), f"case {n + 1}: {S.canonical(got)}")
            self.assertEqual(want[n]["output"], RAW["python_truth"][n])
            for x in got["output"]:
                self.assertTrue(isinstance(x, float) and math.isfinite(x))

    def test_plans_with_its_own_truth(self):
        plan = G.plan(SPEC, truth={"cases": RAW["python_truth_trace"]})
        self.assertEqual(len(plan.steps), 20)
        self.assertEqual(plan.outputs, ["s20", "s17[1]"])
        self.assertEqual(len(plan.expected()), 4)


if __name__ == "__main__":
    unittest.main()
