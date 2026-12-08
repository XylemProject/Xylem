"""Spec-layer tests (PHASE_1_EXIT_CHECKLIST.md §A4). Standard library only.

    python -m unittest xylem.chains_v2.tests.test_spec -v

Positive: one test per (chain, case), 32 in all. Each recomputes the case with the catalog's Python reference functions
and requires the exact bundled `_python_truth.json` entry (inputs, output and full per-step trace, bit-for-bit). C8
alone may instead match within its named libm tolerance (spec.C8_LIBM_ABS_TOLERANCE, spec.truth_match).
Negative: the three fixtures in negative_fixtures/ must each be rejected with exactly their own error code.
Extra: the derived-topology table, legacy specs, segments, tolerance and ref parsing.
"""
import json
import math
import unittest
from pathlib import Path

from xylem.chains_v2 import spec as S

HERE = Path(__file__).resolve().parent
NEG = HERE / "negative_fixtures"

CHAINS = S.bundled_chains()
TRUTH = S.load_truth()
CATALOG = S.PythonCatalog()

# C8 libm tolerance, tasks 2026-12-08-1230 / -1322 (Chasen 2026-12-08): C8's 16-step trig/log chain differs between
# glibc libm (Linux) and UCRT libm (Windows) at ~1e-13. Those are IEEE-754 rounding differences, not wrong answers,
# so C8 gets a named 1e-10 absolute tolerance everywhere it is compared, the truth check included. The value lives
# in spec.py only; every other chain's truth check stays bit-for-bit.
C8_LIBM_ABS_TOLERANCE = S.C8_LIBM_ABS_TOLERANCE
C8_ID = "C8-heavy16"


class PositiveTruth(unittest.TestCase):
    """32 tests, generated below: test_truth_<chain>_case<n>."""


def _make(cid, n):
    def t(self):
        spec = CHAINS[cid]
        got = S.evaluate_case(spec, spec.cases[n], lambda s, a: CATALOG.function(s.job)(*a))
        self.assertEqual(got.pop("problems"), [], "type rule")
        want = TRUTH[cid]["cases"][n]
        if cid in S.LIBM_TOLERANT_CHAINS:  # C8: bit-for-bit on the machine that wrote the truth, else within tol
            self.assertIsNotNone(S.truth_match(spec, got, want), S.canonical(got))
        else:
            self.assertEqual(S.canonical(got), S.canonical(want))
    return t


for _cid in S.CHAIN_ORDER:
    assert len(TRUTH[_cid]["cases"]) == 4
    for _n in range(4):
        setattr(PositiveTruth, f"test_truth_{_cid.split('-')[0]}_case{_n + 1}", _make(_cid, _n))


class NegativeFixtures(unittest.TestCase):
    def _reject(self, name, code):
        with self.assertRaises(S.SpecError) as cm:
            S.load_spec(NEG / f"{name}.json")
        self.assertEqual(cm.exception.codes, {code}, str(cm.exception))

    def test_forward_ref_rejected(self):
        self._reject("forward_ref", "forward_ref")

    def test_cycle_rejected(self):
        self._reject("cycle", "cycle")

    def test_dead_step_rejected(self):
        self._reject("dead_step", "dead_step")


class Extra(unittest.TestCase):
    EXPECTED = {  # CHAIN_DEFINITIONS.md "Derived topology of the 8 chains" (locked)
        "C1-vec-steer": ("linear", 5, 5, [], ["s1"]),
        "C2-scalar-short": ("linear", 5, 5, [], ["s1"]),
        "C3-collision": ("dag", 14, 9, ["s3<-s1", "s4<-s1", "s6<-s2", "s6<-s3", "s8<-s5", "s9<-s7", "s10<-s8",
                                        "s13<-s11[1]"], ["s1", "s2"]),
        "C4-color": ("dag", 6, 5, ["s4<-s1[1]", "s5<-s3", "s5<-s1[2]"], ["s1"]),
        "C5-physics-step": ("dag", 7, 6, ["s4<-s2", "s6<-s2", "s7<-s3"], ["s1", "s3"]),
        "C6-deep24": ("linear", 24, 24, [], ["s1"]),
        "C7-cheap16": ("linear", 16, 16, [], ["s1"]),
        "C8-heavy16": ("linear", 16, 16, [], ["s1"]),
    }

    def test_topology_table(self):
        for cid, (kind, n, crit, nonadj, roots) in self.EXPECTED.items():
            t = S.derive_topology(CHAINS[cid])
            self.assertEqual((t.kind, len(CHAINS[cid].steps), t.critical_path, t.non_adjacent, t.roots),
                             (kind, n, crit, nonadj, roots), cid)
        self.assertEqual({c for c, v in self.EXPECTED.items() if v[0] == "dag"},
                         {"C3-collision", "C4-color", "C5-physics-step"})

    def test_whole_truth_file(self):
        rep = S.verify_truth(CHAINS, TRUTH, CATALOG)
        self.assertEqual(sum(r["exact"] + r["within_tolerance"] for r in rep.values()), 32)
        for cid, r in rep.items():
            self.assertEqual(r["mismatches"], [], cid)
            if cid not in S.LIBM_TOLERANT_CHAINS:
                self.assertEqual((r["exact"], r["within_tolerance"]), (4, 0), cid)  # others: bit-for-bit only

    def test_topology_field_checked(self):
        d = json.loads((S.CHAINS_DIR / "C2-scalar-short.chain.json").read_text(encoding="utf-8"))
        d["topology"] = "linear"
        S.parse_spec(d)
        d["topology"] = "dag"
        with self.assertRaises(S.SpecError) as cm:
            S.parse_spec(d)
        self.assertEqual(cm.exception.codes, {"topology_mismatch"})

    def test_legacy_specs_load(self):
        for name in ("chain_cheap.json", "chain_math_heavy.json"):
            p = S.REPO_ROOT / "examples" / name
            if p.is_file():
                sp = S.load_spec(p)
                self.assertEqual(S.derive_topology(sp).kind, "linear")
                self.assertEqual(sp.cases, [{}])

    def test_bad_refs(self):
        bad = {"id": "x", "inputs": ["x"], "cases": [{"x": 1.0}],
               "steps": [{"id": "s1", "job": "j", "args": ["$prev"]}], "output": ["$s1"]}
        with self.assertRaises(S.SpecError) as cm:
            S.parse_spec(bad)
        self.assertIn("bad_ref", cm.exception.codes)
        bad["steps"][0]["args"] = ["$in.nope", "$s9", "$s1["]
        with self.assertRaises(S.SpecError) as cm:
            S.parse_spec(bad)
        self.assertTrue({"unknown_input", "unknown_step", "bad_ref"} <= cm.exception.codes, cm.exception.codes)

    def test_tolerance_loosening_needs_reason(self):
        d = json.loads((S.CHAINS_DIR / "C8-heavy16.chain.json").read_text(encoding="utf-8"))
        d.pop("tolerance_reason", None)  # C8 ships with a reason (libm tolerance); this test starts without one
        d["tolerance"] = {"rel": 1e-6, "abs": 1e-12}
        with self.assertRaises(S.SpecError) as cm:
            S.parse_spec(d)
        self.assertEqual(cm.exception.codes, {"tolerance_unjustified"})
        d["tolerance_reason"] = "libm divergence located at s3 (asin) by the divergence locator"
        S.parse_spec(d)

    def test_type_rule(self):
        self.assertIsNone(S.type_problem(1.5))
        self.assertIsNone(S.type_problem((1.0, 2.0)))
        for v in (1, True, None, float("nan"), (1.0, 2), float("inf")):
            self.assertIsNotNone(S.type_problem(v), v)

    def test_segments_c3_p2_shape(self):
        # MIX_PATTERNS P2 for C3: py mul x2 -> ray_circle (rs, w_in 7) -> py x6 -> normalize, reflect (rs) ->
        # py mul x2 -> apply_gravity (rs)
        spec = CHAINS["C3-collision"]
        ar = S.arity(spec, TRUTH["C3-collision"]["cases"][0])
        langs = ["py", "py", "rs", "py", "py", "py", "py", "py", "py", "rs", "rs", "py", "py", "rs"]
        segs = S.segments(spec, langs, "py", ar)
        self.assertEqual([s.step_ids for s in segs], [("s3",), ("s10", "s11"), ("s14",)])
        self.assertEqual(segs[0].ins, ("in.px", "in.py", "s1", "s2", "in.cx", "in.cy", "in.r"))
        self.assertEqual((segs[0].w_in, segs[0].w_out), (7, 1))
        self.assertEqual(segs[1].ins, ("s8", "s9", "in.vx", "in.vy"))
        self.assertEqual(segs[1].outs, ("s11[0]", "s11[1]"))  # s10 is consumed inside the segment
        self.assertEqual(segs[2].outs, ("s14",))

    def test_segments_c4_whole_tuple_and_pure(self):
        spec = CHAINS["C4-color"]
        ar = S.arity(spec, TRUTH["C4-color"]["cases"][0])
        segs = S.segments(spec, ["rs", "py", "py", "py", "rs", "rs"], "py", ar)
        self.assertEqual(segs[0].outs, ("s1[0]", "s1[1]", "s1[2]"))
        self.assertEqual(segs[1].ins, ("s3", "s4", "s1[2]", "in.r", "in.g", "in.b", "in.t"))
        self.assertEqual(segs[1].outs, ("s6[0]", "s6[1]", "s6[2]"))
        self.assertEqual(S.segments(spec, ["py"] * 6, "py", ar), [])  # pure host: no crossings

    def test_within_tolerance(self):
        tol = {"rel": 1e-9, "abs": 1e-12}
        self.assertTrue(S.within_tolerance([1.0, 0.0], [1.0 + 5e-10, 5e-13], tol))
        self.assertFalse(S.within_tolerance([1.0], [1.0 + 1e-8], tol))
        self.assertFalse(S.within_tolerance([1.0], [1.0, 2.0], tol))


class C8LibmTolerance(unittest.TestCase):
    """Task 2026-12-08-1230 commit 1: C8 alone carries C8_LIBM_ABS_TOLERANCE; the rest keep the default."""

    def test_c8_uses_named_abs_tolerance_with_reason(self):
        c8 = CHAINS[C8_ID]
        self.assertEqual(c8.tolerance["abs"], C8_LIBM_ABS_TOLERANCE)
        self.assertEqual(c8.tolerance["rel"], S.DEFAULT_TOLERANCE["rel"])  # only abs is loosened
        self.assertIn("libm", c8.raw.get("tolerance_reason", ""))

    def test_other_chains_keep_default_comparison(self):
        for cid in S.CHAIN_ORDER:
            if cid != C8_ID:
                for k in ("rel", "abs"):  # unchanged: never looser than the default (C2/C4 are tighter, rel 1e-12)
                    self.assertLessEqual(CHAINS[cid].tolerance[k], S.DEFAULT_TOLERANCE[k], (cid, k))
                self.assertNotIn("tolerance_reason", CHAINS[cid].raw, cid)

    def test_c8_accepts_libm_noise_and_rejects_real_error(self):
        tol = CHAINS[C8_ID].tolerance
        for want in (0.0, 1e-6, 0.5176936468355962, 90.0):
            self.assertTrue(S.within_tolerance([want + 3e-13], [want], tol), want)  # ~1e-13 libm rounding
        self.assertTrue(S.within_tolerance([5e-11], [0.0], tol))  # near zero: abs term carries it
        self.assertFalse(S.within_tolerance([5e-11], [0.0], S.DEFAULT_TOLERANCE))  # the old bound would not
        self.assertFalse(S.within_tolerance([1e-9], [0.0], tol))
        self.assertFalse(S.within_tolerance([0.5176936468355962 + 1e-6], [0.5176936468355962], tol))


class C8TruthCheckTolerance(unittest.TestCase):
    """Task 2026-12-08-1322 fix 1: the Python-truth check uses the same named tolerance as the C8 chain tests, so a
    Linux libm last-digit difference (45.00000000000001 vs 45.0) passes it; real errors and other chains don't."""

    @staticmethod
    def _bumped(case, sid, new):
        c = json.loads(json.dumps(case))
        for row in c["trace"]:
            if row[0] == sid:
                row[1] = new(row[1])
        return c

    def test_one_place_of_truth(self):
        self.assertEqual(S.LIBM_TOLERANT_CHAINS, (C8_ID,))
        raw = json.loads((S.CHAINS_DIR / f"{C8_ID}.chain.json").read_text(encoding="utf-8"))
        self.assertEqual(raw["tolerance"]["abs"], S.C8_LIBM_ABS_TOLERANCE)  # chain file pinned to the constant
        self.assertEqual(CHAINS[C8_ID].tolerance["abs"], S.C8_LIBM_ABS_TOLERANCE)

    def test_c8_last_digit_difference_passes(self):
        spec, want = CHAINS[C8_ID], TRUTH[C8_ID]["cases"][0]
        self.assertEqual(S.truth_match(spec, want, want), "exact")
        last = spec.steps[-1].id
        for sid in ("s1", "s5", last):
            got = self._bumped(want, sid, lambda v: math.nextafter(v, math.inf))  # one ulp, like 45.0 -> 45.00..01
            if sid == last:
                got["output"] = [math.nextafter(v, math.inf) for v in got["output"]]
            self.assertNotEqual(S.canonical(got), S.canonical(want))
            self.assertEqual(S.truth_match(spec, got, want), "tolerance", sid)
        got = self._bumped(want, "s1", lambda v: 45.00000000000001 if v == 45.0 else v + 3e-14)
        self.assertEqual(S.truth_match(spec, got, want), "tolerance")

    def test_c8_real_error_still_fails(self):
        spec, want = CHAINS[C8_ID], TRUTH[C8_ID]["cases"][0]
        self.assertIsNone(S.truth_match(spec, self._bumped(want, "s3", lambda v: v + 1e-6), want))
        got = json.loads(json.dumps(want))
        got["output"] = [v + 1e-6 for v in got["output"]]
        self.assertIsNone(S.truth_match(spec, got, want))
        got = json.loads(json.dumps(want))
        got["inputs"] = {k: math.nextafter(v, math.inf) for k, v in got["inputs"].items()}  # inputs stay exact
        self.assertIsNone(S.truth_match(spec, got, want))
        got = json.loads(json.dumps(want))
        got["trace"][0][2] = "int"  # kind change
        self.assertIsNone(S.truth_match(spec, got, want))

    def test_other_chains_stay_bit_exact(self):
        for cid in S.CHAIN_ORDER:
            if cid == C8_ID:
                continue
            want = TRUTH[cid]["cases"][0]
            sid = CHAINS[cid].steps[0].id
            got = self._bumped(want, sid, lambda v: [math.nextafter(x, math.inf) for x in v] if isinstance(v, list)
                               else math.nextafter(v, math.inf))
            self.assertIsNone(S.truth_match(CHAINS[cid], got, want), cid)


if __name__ == "__main__":
    unittest.main()
