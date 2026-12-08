"""Tests for the chain runner, generators and sabotage fixtures (task 1032).

  python -m unittest xylem.chains_v2.tests.test_runner -v
Default run: rules, accounting, DP exactness, the 32 positive cases end to end through generated P1-python and
P2 (ctypes -> Rust) artifacts, the 3 negative fixtures, the 3 sabotage fixtures, and a timed trivial chain (quick
config). Toolchain-dependent tests skip when the toolchain is missing.
XYLEM_CHAINS_ALL=1 also builds and checks every P1/P1n/P2/P2u/P3-outptr/P4-mix setup of all 8 chains (minutes).

Cost tables in the P5 tests are synthetic, made up to exercise the choice rules. They are not measurements.
"""
from __future__ import annotations

import itertools
import json
import math
import os
import shutil
import unittest
from pathlib import Path
from unittest import mock

from xylem.bench2 import driver as D
from xylem.chains_v2 import runner as R
from xylem.chains_v2 import sabotage_fixtures as SAB
from xylem.chains_v2 import spec as S
from xylem.chains_v2.generators import common as G
from xylem.chains_v2.generators import p5_routing as P5

HERE = Path(__file__).resolve().parent
HAS_RUST = bool(shutil.which("rustc"))
HAS_GCC = bool(shutil.which("gcc")) and bool(shutil.which("g++"))
ALL = os.environ.get("XYLEM_CHAINS_ALL") == "1"


def _plan(cid):
    return G.plan(S.bundled_chains()[cid])


def _flat_grid(pairs: dict) -> P5.CrossingModel:
    return P5.CrossingModel({k: {(wi, wo): c for wi in P5.W_IN for wo in P5.W_OUT} for k, c in pairs.items()})


class Rules(unittest.TestCase):
    def test_hot_set(self):
        hot = ["xylem:physics.ray_circle", "xylem:render.hsv_to_rgb", "xylem:math.sin_deg", "xylem:math.sinc",
               "xylem:math.sqrt_safe", "xylem:math.hypot3", "xylem:math.expm1", "xylem:math.log1p",
               "xylem:math.noise1_safe", "xylem:math.damp", "xylem:math.normalize_2d", "xylem:math.dot_2d",
               "xylem:math.length_2d", "xylem:math.smoothstep01", "xylem:math.smootherstep_safe"]
        glue = ["xylem:math.inc", "xylem:math.add", "xylem:math.lerp", "xylem:math.inverse_lerp", "xylem:math.fract",
                "xylem:math.approach", "xylem:math.wrap_value", "xylem:math.mix", "xylem:math.remap_safe",
                "xylem:math.radians", "xylem:math.saturate_safe"]
        for j in hot:
            self.assertTrue(R.is_hot(j), j)
        for j in glue:
            self.assertFalse(R.is_hot(j), j)

    def test_integer_typed_port_is_not_usable(self):
        P = G.ports()
        # approx_equal: the last Rust port with an integer-typed signature and a C++ port (task 2026-12-08-1240 made
        # the other 13 f64). Its i32 is the optional-bool return code, but the signature rule excludes it all the same.
        self.assertIn("i32", P.signature_problem("rust", "xylem:math.approx_equal"))
        self.assertFalse(P.usable("rust", "xylem:math.approx_equal"))
        self.assertEqual(R.native_for("xylem:math.approx_equal"), "cpp")  # fallback order Rust > C++ > C
        self.assertEqual(R.native_for("xylem:math.normalize_2d"), "rust")
        self.assertIsNone(P.signature_problem("rust", "xylem:math.normalize_2d"))

    def test_java_header_fallback(self):
        self.assertTrue(G.ports().path("java", "xylem:math.double").endswith("DoubleValue.java"))

    def test_plan_spreads_tuples_and_names(self):
        p = _plan("C3-collision")
        s11 = next(s for s in p.steps if s.sid == "s11")
        self.assertEqual([a.text for a in s11.args], ["in_vx", "in_vy", "v_s10_0", "v_s10_1"])
        self.assertEqual(p.outputs, ["s5", "s7", "s12", "s14"])
        self.assertEqual(G.lit(2), "2.0")
        self.assertEqual(G.var("s10[1]"), "v_s10_1")


class Accounting(unittest.TestCase):
    def test_p1(self):
        p = _plan("C1-vec-steer")
        st = R.Setup(p.spec.id, "P1", "rust", ("rust",) * 5)
        self.assertEqual(R.handoffs(st, p), {"H0": 4, "H1": 0, "H2": 0, "H3": 0})
        self.assertEqual(st.id, "C1-vec-steer:P1/rs")

    def test_p2_and_p2u(self):
        p = _plan("C1-vec-steer")
        p2, p2u = R.p2_setups(p)
        self.assertEqual(p2.langs, ("rust", "rust", "rust", "python", "rust"))
        self.assertEqual(p2.id, "C1-vec-steer:P2/py+rs(4)")
        self.assertEqual(R.handoffs(p2, p), {"H0": 2, "H1": 0, "H2": 4, "H3": 0})  # 2 segments x 2
        self.assertEqual(R.handoffs(p2u, p), {"H0": 0, "H1": 0, "H2": 8, "H3": 0})  # 4 hot steps x 2
        lay = G.segment_layout(p, list(p2u.langs), "python", unsegmented=True)
        self.assertEqual([sg.step_ids for _k, sg in lay], [("s1",), ("s2",), ("s3",), ("s5",)])

    def test_c3_p2_shape_matches_design(self):
        p = _plan("C3-collision")
        lay = G.segment_layout(p, list(R.p2_setups(p)[0].langs), "python")
        self.assertEqual([(sg.step_ids, sg.w_in, sg.w_out) for _k, sg in lay],
                         [(("s3",), 7, 1), (("s10", "s11"), 4, 2), (("s14",), 3, 1)])

    def test_cpp_host_is_h1_and_today_is_h2_h3(self):
        p = _plan("C1-vec-steer")
        st = R.Setup(p.spec.id, "P5a", "cpp", ("rust", "rust", "cpp", "cpp", "rust"))
        self.assertEqual(R.handoffs(st, p), {"H0": 2, "H1": 4, "H2": 0, "H3": 0})
        today = R.Setup(p.spec.id, "P5-today", "python", ("rust", "go", "python", "python", "cpp"))
        self.assertEqual(R.handoffs(today, p), {"H0": 1, "H1": 0, "H2": 4, "H3": 2})

    def test_plan_table_every_chain(self):
        rows = R.plan_table()
        ids = [r["setup"] for r in rows]
        self.assertEqual(len(ids), len(set(ids)))
        for cid in S.CHAIN_ORDER:
            self.assertTrue(any(i.startswith(cid + ":P2/") for i in ids), cid)
            self.assertTrue(any(i.startswith(cid + ":P3-outptr/") for i in ids), cid)


class Routing(unittest.TestCase):
    def setUp(self):
        self.p = _plan("C1-vec-steer")
        self.ns = {}
        for s in self.p.steps:
            self.ns[(s.sid, "python")] = 40.0
            self.ns[(s.sid, "rust")] = 5.0 if s.sid != "s4" else 50.0

    def test_greedy_ignores_handoffs(self):
        self.assertEqual(P5.choose_greedy(self.p, self.ns, ("python", "rust")),
                         ["rust", "rust", "rust", "python", "rust"])

    def test_dp_prefers_one_segment_when_crossings_are_dear(self):
        langs, cost = P5.choose_dp(self.p, self.ns, _flat_grid({("python", "rust"): 100.0}), "python",
                                   ("python", "rust"))
        self.assertEqual(langs, ["rust"] * 5)  # one segment: 4*5 + 50 + 100
        self.assertAlmostEqual(cost, 170.0)

    def test_dp_is_exact_against_brute_force(self):
        cm = _flat_grid({("python", "rust"): 30.0})
        for cid in ("C1-vec-steer", "C4-color", "C5-physics-step"):
            p = _plan(cid)
            ns = {}
            for i, s in enumerate(p.steps):
                ns[(s.sid, "python")] = 20.0 + 7 * (i % 3)
                ns[(s.sid, "rust")] = 4.0 + 31 * (i % 2)
            langs, cost = P5.choose_dp(p, ns, cm, "python", ("python", "rust"))
            brute = min(P5.predicted(p, list(a), ns, cm, "python")
                        for a in itertools.product(("python", "rust"), repeat=len(p.steps)))
            self.assertAlmostEqual(cost, brute, msg=cid)
            self.assertAlmostEqual(P5.predicted(p, langs, ns, cm, "python"), cost, msg=cid)

    def test_missing_row_stays_in_host(self):
        ns = dict(self.ns)
        del ns[("s2", "rust")]
        self.assertEqual(P5.choose_greedy(self.p, ns, ("python", "rust"))[1], "python")
        langs, _ = P5.choose_dp(self.p, ns, _flat_grid({("python", "rust"): 1.0}), "python", ("python", "rust"))
        self.assertEqual(langs[1], "python")

    def test_crossing_model_interpolates_and_flags(self):
        g = {(wi, wo): 10.0 * wi + wo for wi in P5.W_IN for wo in P5.W_OUT}
        cm = P5.CrossingModel({("python", "rust"): g})
        self.assertAlmostEqual(cm.cost("python", "rust", 3, 2), 32.0)  # between w_in 2 and 4
        self.assertEqual(cm.cost("python", "python", 9, 9), 0.0)
        self.assertTrue(math.isinf(cm.cost("python", "go", 1, 1)))
        self.assertEqual(cm.flags, [])
        cm.cost("python", "rust", 10, 1)
        self.assertTrue(cm.flags and "extrapolated" in cm.flags[0])


class EndToEnd(unittest.TestCase):
    """The 32 positive cases (8 chains x 4) executed through generated artifacts, not only validated."""

    def test_32_cases_p1_python(self):
        n = 0
        for cid in S.CHAIN_ORDER:
            p = _plan(cid)
            r = R.integrity(R.Setup(cid, "P1", "python", ("python",) * len(p.steps)), p)
            self.assertTrue(r["ok"], r)
            if cid not in S.LIBM_TOLERANT_CHAINS:  # C8: libm may differ from the truth machine's (task 1322 fix 1)
                self.assertEqual(r["exact_cases"], r["cases"], cid)  # same Python functions: bit-exact
            n += r["cases"]
        self.assertEqual(n, 32)

    @unittest.skipUnless(HAS_RUST, "rustc not on PATH")
    def test_32_cases_p2_ctypes_rust(self):
        n = 0
        for cid in S.CHAIN_ORDER:
            p = _plan(cid)
            r = R.integrity(R.p2_setups(p)[0], p)
            self.assertTrue(r["ok"], r)
            n += r["cases"]
        self.assertEqual(n, 32)

    @unittest.skipUnless(HAS_RUST and HAS_GCC, "rustc / g++ not on PATH")
    def test_cpp_host_h1_build(self):
        p = _plan("C1-vec-steer")
        st = R.Setup(p.spec.id, "P5a", "cpp", ("rust", "rust", "cpp", "cpp", "rust"), "cpp-fnptr")
        r = R.integrity(st, p)
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["handoffs"]["H1"], 4)

    def test_negative_fixtures_rejected_before_generation(self):
        for name, code in (("forward_ref", "forward_ref"), ("cycle", "cycle"), ("dead_step", "dead_step")):
            with self.assertRaises(S.SpecError) as cm:
                G.plan(S.load_spec(HERE / "negative_fixtures" / f"{name}.json"))
            self.assertIn(code, cm.exception.codes)

    def test_trace_build_locates_divergence(self):
        p = _plan("C2-scalar-short")
        labels = p.trace_labels()
        want = R.expected_for(p, labels)[0]
        got = list(want)
        got[2] += 1.0  # s3 wrong
        self.assertEqual(R.first_divergence(labels, got, want, p.spec.tolerance), "s3")


class Sabotage(unittest.TestCase):
    def test_forward_ref(self):
        fx = SAB.fixtures()["forward_ref"]
        self.assertEqual(SAB.check("forward_ref", SAB.run_forward_ref(fx), fx["expect"]), [])

    @unittest.skipUnless(HAS_RUST, "rustc not on PATH")
    def test_broken_struct(self):
        fx = SAB.fixtures()["broken_struct"]
        got = SAB.run_broken_struct(fx)
        self.assertEqual(SAB.check("broken_struct", got, fx["expect"]), [], got)

    @unittest.skipUnless(HAS_GCC, "gcc not on PATH")
    def test_dropped_escape(self):
        fx = SAB.fixtures()["dropped_escape"]
        got = SAB.run_dropped_escape(fx)
        self.assertEqual(SAB.check("dropped_escape", got, fx["expect"]), [], got)
        self.assertIn("checksum", got["detail"])


class Timing(unittest.TestCase):
    def test_trivial_chain_through_driver(self):
        sp = R.trivial_chain(n=3)
        p = G.plan(sp)
        st = R.Setup(sp.id, "P1", "python", ("python",) * 3)
        cfg = D.Config(target_ms=20.0, runs=3, lin_runs=1)
        row = R.time_setup(st, p, cfg, log=lambda *_: None)
        self.assertEqual(row.result, "timed", row.detail)
        self.assertIs(row.checksum_ok, True)
        self.assertGreater(row.median_ns, 0)
        self.assertEqual(row.probe, R.expected_for(p, p.outputs))


# ---------------------------------------------------------------------------------------------------------------
# Task 2026-12-08-1230 (Chasen's decisions 2026-12-08 12:20-12:25): C8 hot list, Rust float gap, P5-today
# candidate exclusions, child-process pinning. Cost tables are synthetic, as above.


class RevisionC8HotList(unittest.TestCase):
    C8 = "C8-heavy16"

    def test_c8_hot_list_all_hot_by_chain_level_override(self):
        # C8 chain-level override (Chasen 2026-12-08 14:10 CT): all 16 C8 steps hot. Supersedes task 1322 fix 5
        # (radians, wrap_degrees_safe, saturate_safe glue; triangle_wave_safe hot).
        p = _plan(self.C8)
        self.assertEqual(R.hot_steps(p), {s.sid for s in p.steps})
        self.assertEqual(len(R.hot_steps(p)), 16)
        self.assertTrue(all(cls == "hot" for _sid, _job, cls in R.HOT_LIST_OVERRIDES[self.C8]))
        # the four borderline steps are exactly those the written MIX_PATTERNS rule doesn't call hot; the generic
        # rule (is_hot) is unchanged, it just doesn't decide C8
        self.assertEqual({s.sid for s in p.steps if not R.is_hot(s.job)}, set(R.HOT_LIST_RULINGS[self.C8]))
        self.assertEqual(set(R.HOT_LIST_RULINGS[self.C8]), {"s5", "s14", "s15", "s16"})

    def test_c8_p2_shape(self):
        # all 16 steps hot: 1 Rust segment, 2 crossings (P2u: 16 hot steps x 2 = 32), as CHAIN_DEFINITIONS defines C8.
        p = _plan(self.C8)
        p2, p2u = R.p2_setups(p)
        self.assertEqual(p2.id, "C8-heavy16:P2/py+rs(16)")
        lay = G.segment_layout(p, list(p2.langs), "python")
        self.assertEqual([(sg.step_ids[0], sg.step_ids[-1]) for _k, sg in lay], [("s1", "s16")])
        self.assertEqual(all(sg.lang == "rust" for _k, sg in lay), True)
        self.assertEqual(R.handoffs(p2, p)["H2"], 2)
        self.assertEqual(R.handoffs(p2u, p)["H2"], 32)

    def test_other_chains_keep_the_rule(self):
        for cid in S.CHAIN_ORDER:
            if cid != self.C8:
                p = _plan(cid)
                self.assertEqual(R.hot_steps(p), {s.sid for s in p.steps if R.is_hot(s.job)}, cid)

    def test_stale_override_is_refused(self):
        d = json.loads((S.CHAINS_DIR / f"{self.C8}.chain.json").read_text(encoding="utf-8"))
        d["steps"][4]["job"] = "xylem:math.degrees"  # s5 (radians): an edit to any listed step must be refused
        with self.assertRaises(ValueError):
            R.hot_steps(G.plan(S.parse_spec(d), truth=S.load_truth()[self.C8]))


_WIN_ONLY = ("<windows.h>", "__declspec", "LoadLibrary", "GetProcAddress", "HMODULE")


def _unguarded_windows_lines(text: str) -> list:
    """Lines using a Windows-only construct outside the true branch of `#if defined(_WIN32)` (task 1322 fix 2)."""
    stack, bad = [], []  # stack: True while inside a _WIN32-only branch
    for line in text.splitlines():
        t = line.strip()
        if t.startswith("#if"):
            stack.append(t.replace(" ", "") in ("#ifdefined(_WIN32)", "#ifdef_WIN32"))
        elif t.startswith("#else") and stack:
            stack[-1] = False
        elif t.startswith("#endif") and stack:
            stack.pop()
        elif any(w in t for w in _WIN_ONLY) and not any(stack):
            bad.append(line)
    return bad


class LinuxPortability(unittest.TestCase):
    def test_cpp_host_glue_guards_the_windows_loader(self):
        p = _plan("C1-vec-steer")
        a = P5.cpp_host(p, ["rust", "rust", "cpp", "cpp", "rust"], "C1-vec-steer:P5a/cpp+rs(3)")
        src = a.sources["glue.cpp"]
        self.assertEqual(_unguarded_windows_lines(src), [])
        self.assertIn("#include <dlfcn.h>", src)
        self.assertLess(src.index("#include <windows.h>"), src.index("@@XY_HARNESS_PATH@@"))  # harness sees _WINDOWS_
        for lg, files in a.native:
            for name, text in files.items():
                self.assertEqual(_unguarded_windows_lines(text), [], (lg, name))

    def test_segment_libraries_guard_dllexport(self):
        from xylem.chains_v2.generators import native_segments as NS
        for lg in ("cpp", "c"):  # library() emits in `lg`; the layout only supplies the step ids
            checked = 0
            for cid in S.CHAIN_ORDER:
                p = _plan(cid)
                layout = G.segment_layout(p, list(R.p2_setups(p)[0].langs), "python")
                if not layout or not all(G.ports().usable(lg, s.job) for _k, sg in layout
                                         for s in p.steps if s.sid in sg.step_ids):
                    continue
                for name, text in NS.library(p, lg, layout, "sbv").items():
                    self.assertEqual(_unguarded_windows_lines(text), [], (lg, cid, name))
                    self.assertIn('__attribute__((visibility("default")))', text)
                checked += 1
            self.assertGreater(checked, 0, lg)

    def test_the_checker_catches_an_unguarded_header(self):
        self.assertEqual(_unguarded_windows_lines("#include <windows.h>\n"), ["#include <windows.h>"])
        self.assertEqual(_unguarded_windows_lines("#if defined(_WIN32)\n#include <windows.h>\n#else\n#endif\n"), [])
        self.assertEqual(len(_unguarded_windows_lines("#if defined(_WIN32)\n#else\n__declspec(x)\n#endif\n")), 1)


class _SimulatedRustGap:
    """Make Rust approach/wrap_value look integer-typed, whatever the working tree has (task 1226 may have landed)."""

    def setUp(self):
        orig = G.PortIndex.signature_problem

        def fake(ports_self, backend, job):
            if backend == "rust" and job in R.RUST_FLOAT_GAP_JOBS:
                return "integer-typed signature (i32): simulated by the test"
            return orig(ports_self, backend, job)
        self._patch = mock.patch.object(G.PortIndex, "signature_problem", fake)
        self._patch.start()
        G._PORTS = None

    def tearDown(self):
        self._patch.stop()
        G._PORTS = None


class RevisionRustGap(_SimulatedRustGap, unittest.TestCase):
    def test_only_c2_and_c6_pure_rust_marked_incomplete(self):
        marked = {}
        for cid in S.CHAIN_ORDER:
            inc = [s for s in R.p1_setups(_plan(cid)) if s.incomplete]
            if inc:
                marked[cid] = sorted(s.id for s in inc)
                for s in inc:
                    self.assertEqual(s.incomplete, "incomplete — Rust float gap in approach/wrap_value")
                    self.assertEqual(s.host, "rust")
        self.assertEqual(marked, {"C2-scalar-short": ["C2-scalar-short:P1/rs", "C2-scalar-short:P1n/rs"],
                                  "C6-deep24": ["C6-deep24:P1/rs", "C6-deep24:P1n/rs"]})

    def test_other_c2_c6_setups_run_normally(self):
        for cid in ("C2-scalar-short", "C6-deep24"):
            p = _plan(cid)
            others = [s for s in R.setups_for(p, ("P1", "P1n", "P2", "P2u")) if not s.incomplete]
            self.assertTrue(any(s.host == "python" and s.pattern == "P1" for s in others), cid)
            self.assertTrue(any(s.pattern == "P2" for s in others), cid)

    def test_incomplete_is_never_built_or_timed(self):
        p = _plan("C2-scalar-short")
        st = next(s for s in R.p1_setups(p) if s.incomplete)
        r = R.integrity(st, p)
        self.assertIsNone(r["ok"])
        self.assertEqual(r["incomplete"], R.RUST_FLOAT_GAP_MARKER)
        with self.assertRaises(R.IncompleteSetup):
            R.time_setup(st, p)
        self.assertTrue(any(row["segments"] == "INCOMPLETE" for row in R.plan_table(["C2-scalar-short"])))

    def test_p5_drops_rust_on_gap_steps_only(self):
        for cid in ("C2-scalar-short", "C6-deep24"):
            p = _plan(cid)
            gap = {sid for sid, _j in R.rust_float_gap(p)}
            self.assertTrue(gap, cid)
            ns = {}
            for s in p.steps:
                ns[(s.sid, "python")], ns[(s.sid, "cpp")], ns[(s.sid, "rust")] = 40.0, 20.0, 1.0
            cm = _flat_grid({("python", "rust"): 2.0, ("cpp", "rust"): 2.0})
            for st in R.p5_setups(p, ns, cm):
                for s, lg in zip(p.steps, st.langs):
                    if s.sid in gap:
                        self.assertNotEqual(lg, "rust", (st.id, s.sid))
                self.assertTrue(any("rust excluded at" in n for n in st.notes), st.id)
            g = next(st for st in R.p5_setups(p, ns, cm) if st.pattern == "P5g" and st.host == "python")
            self.assertEqual([lg for s, lg in zip(p.steps, g.langs) if s.sid not in gap],
                             ["rust"] * (len(p.steps) - len(gap)))  # Director still takes Rust elsewhere


class RevisionRustGapLive(unittest.TestCase):
    def test_marker_follows_the_live_port(self):
        for cid in S.CHAIN_ORDER:
            p = _plan(cid)
            gap = R.rust_float_gap(p)
            inc = [s for s in R.p1_setups(p) if s.incomplete]
            self.assertEqual(bool(inc), bool(gap), cid)
            if not gap and cid in ("C2-scalar-short", "C6-deep24"):  # f64 ports present: pure Rust is a real setup
                self.assertTrue(any(s.id == f"{cid}:P1/rs" for s in R.p1_setups(p)), cid)


class RevisionP5Today(unittest.TestCase):
    def _ns(self, p, langs):
        ns = {}
        for s in p.steps:
            for i, lg in enumerate(langs):
                ns[(s.sid, lg)] = 10.0 + 5 * i
        return ns

    def test_every_chain_keeps_p5_today_with_exclusions(self):
        cm = _flat_grid({("python", "rust"): 2.0, ("cpp", "rust"): 2.0})
        for cid in S.CHAIN_ORDER:
            p = _plan(cid)
            ns = self._ns(p, ["go", "java", "rust", "python"])  # go fastest everywhere
            today = [st for st in R.p5_setups(p, ns, cm, today_exclusions={"go": "simulated", "python": "ignored"})
                     if st.pattern == "P5-today"]
            self.assertEqual(len(today), 1, cid)
            self.assertNotIn("go", today[0].langs, cid)
            self.assertIn("java", today[0].langs, cid)  # next-best candidate takes over
            self.assertTrue(any("excluded from candidates: go" in n for n in today[0].notes), cid)
            self.assertIn(R.p5_today.PIN_NOTE, today[0].notes)

    def test_generated_module_pins_before_loads_and_children_after(self):
        p = _plan("C1-vec-steer")
        a = R.p5_today.generate(p, ["python"] * len(p.steps), "C1-vec-steer:P5-today/py")
        src = a.sources["chain_today.py"]
        self.assertLess(src.index("_xy_pin.pin_self()"), src.index(".load("))
        self.assertGreater(src.index("_xy_pin.pin_children(_xy_cpu)"), src.rindex(".load("))
        self.assertIn(R.p5_today.PIN_NOTE, a.notes)

    def test_p5_today_python_through_registry_is_correct(self):
        p = _plan("C1-vec-steer")
        st = R.Setup(p.spec.id, "P5-today", "python", ("python",) * len(p.steps), "registry")
        r = R.integrity(st, p)
        self.assertTrue(r["ok"], r)

    def test_probe(self):
        p = _plan("C2-scalar-short")
        self.assertEqual(R.p5_today.probe(p, ["python"], R.expected_for), {"python": None})
        self.assertEqual(R.p5_today.probe(p, ["nope"], R.expected_for), {"nope": "no registry backend"})

        class Wrong:  # a backend that loads but returns the wrong value
            implemented = True

            def find_toolchain(self):
                return "fake"

            def load(self, *a):
                return None

            def call(self, loaded, args):
                return 12345.0
        import xylem.backends.registry as REG
        with mock.patch.object(REG, "get_backend_for_language", lambda lg: Wrong()), \
                mock.patch.object(G.PortIndex, "usable", lambda self, b, j: True), \
                mock.patch.object(G.PortIndex, "path", lambda self, b, j: __file__), \
                mock.patch.object(G.PortIndex, "function", lambda self, b, j: "f"):
            why = R.p5_today.probe(p, ["python"], R.expected_for)["python"]
        self.assertIn("wrong value", why)


@unittest.skipUnless(os.name == "nt" and os.environ.get("XYLEM_BENCH2_NOPIN") != "1" and D.pin_choice() is not None,
                     "Windows pinning only")
class RevisionChildPinning(unittest.TestCase):
    SCRIPT = r'''
import json, os, subprocess, sys, time
sys.path.insert(0, sys.argv[1])
from xylem.chains_v2 import child_pinning as CP
sleep = [sys.executable, "-c", "import time; time.sleep(30)"]
early = subprocess.Popen(sleep)                      # started before the parent pins: must be repaired
cpu = CP.pin_self()
late = subprocess.Popen(sleep)                       # started after: inherits
time.sleep(0.5)
before = {"early": CP.affinity(early.pid), "late": CP.affinity(late.pid)}
rec = CP.pin_children(cpu)
after = {"early": CP.affinity(early.pid), "late": CP.affinity(late.pid), "self": CP.affinity(os.getpid())}
for p in (early, late):
    p.kill()
print(json.dumps({"cpu": cpu, "before": before, "after": after, "rec": rec}))
'''

    def test_children_share_the_parent_cpu(self):
        import json
        import subprocess
        import sys
        out = subprocess.run([sys.executable, "-c", self.SCRIPT, str(S.REPO_ROOT)], capture_output=True, text=True,
                             timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr)
        d = json.loads(out.stdout.strip().splitlines()[-1])
        want = 1 << d["cpu"]
        self.assertEqual(d["cpu"], D.pin_choice())  # the driver's CPU
        self.assertEqual(d["before"]["late"], want)  # inherited from the pinned parent
        self.assertEqual(d["after"], {"early": want, "late": want, "self": want})
        self.assertTrue(len(d["rec"]) >= 2 and all(r["pinned"] for r in d["rec"]), d["rec"])


@unittest.skipUnless(ALL, "set XYLEM_CHAINS_ALL=1 to build every setup of every chain")
class EverySetup(unittest.TestCase):
    def test_every_setup_every_chain(self):
        bad = []
        for cid in S.CHAIN_ORDER:
            p = _plan(cid)
            for st in R.setups_for(p, ("P1", "P1n", "P2", "P2u", "P3", "P4-mix"), "outptr"):
                r = R.integrity(st, p)
                if not r["ok"]:
                    bad.append(r)
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
