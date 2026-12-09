"""Harness pool split (task 2026-12-08-1625, Chasen 2026-12-08): correctness pool vs timing pool.

    python -m unittest xylem.bench2.tests.test_harness_pools -v

Two layers, both checked:
  hasher/harness_pool.py  CORRECTNESS and TIMING LRU pools: a timing harness never evicts a correctness harness and
                          vice versa; a process is in one pool at a time.
  bench2/driver.PipeTarget TIMING_POOL (1 live, pinned) and CORRECTNESS_POOL (up to 3 live, unpinned): separate slots,
                          so neither blocks the other; the child gets XYLEM_HARNESS_POOL=<pool>.
"""
from __future__ import annotations

import os
import sys
import threading
import unittest
from unittest import mock

from xylem.bench2 import driver as D
from xylem.chains_v2.generators import p5_today
from xylem.hasher import harness_pool as HP


class FakeHarness:
    def __init__(self, name):
        self.name = name
        self.closed = False

    def close(self):
        self.closed = True


def _fresh(pool):
    """Empty a pool between tests (they're process-wide)."""
    with pool._lock:
        pool._live.clear()
        pool._peak = 0
        pool._evictions = 0
    pool._pinner = None


class PoolSeparation(unittest.TestCase):
    def setUp(self):
        for p in HP.POOLS.values():
            _fresh(p)
        self._env = mock.patch.dict(os.environ, {"XYLEM_MAX_HARNESSES": "3", "XYLEM_TIMING_MAX_HARNESSES": "3"})
        self._env.start()
        self._was = HP._active

    def tearDown(self):
        for p in HP.POOLS.values():
            _fresh(p)
        HP._active = self._was
        self._env.stop()

    def _fill(self, pool, n, tag):
        hs = [FakeHarness(f"{tag}{i}") for i in range(n)]
        for h in hs:
            pool.make_room()
            pool.track(h)
        return hs

    def test_timing_never_evicts_correctness(self):
        corr = self._fill(HP.CORRECTNESS, 3, "c")
        tim = self._fill(HP.TIMING, 10, "t")  # 7 timing evictions, all inside the timing pool
        self.assertEqual([h.closed for h in corr], [False] * 3)
        self.assertTrue(all(HP.CORRECTNESS.holds(h) for h in corr))
        self.assertFalse(any(HP.evicted(h) for h in corr))
        self.assertEqual(HP.CORRECTNESS.eviction_count(), 0)
        self.assertEqual(HP.TIMING.eviction_count(), 7)
        self.assertEqual(sum(h.closed for h in tim), 7)
        self.assertEqual(HP.TIMING.live_count(), 3)

    def test_correctness_never_evicts_timing(self):
        tim = self._fill(HP.TIMING, 3, "t")
        corr = self._fill(HP.CORRECTNESS, 10, "c")
        self.assertEqual([h.closed for h in tim], [False] * 3)
        self.assertTrue(all(HP.TIMING.holds(h) for h in tim))
        self.assertEqual(HP.TIMING.eviction_count(), 0)
        self.assertEqual(HP.CORRECTNESS.eviction_count(), 7)
        self.assertEqual(HP.CORRECTNESS.live_count(), 3)
        self.assertEqual(sum(h.closed for h in corr), 7)

    def test_separate_caps(self):
        with mock.patch.dict(os.environ, {"XYLEM_MAX_HARNESSES": "3", "XYLEM_TIMING_MAX_HARNESSES": "5"}):
            self.assertEqual(HP.CORRECTNESS.limit(), 3)
            self.assertEqual(HP.TIMING.limit(), 5)

    def test_module_api_follows_owner_pool(self):
        HP._active = HP.TIMING
        h = FakeHarness("t")
        HP.make_room()
        HP.track(h)
        self.assertIs(h.xylem_pool, HP.TIMING)
        self.assertEqual(HP.CORRECTNESS.live_count(), 0)
        HP._active = HP.CORRECTNESS  # touch/untrack still go to the harness's own pool
        HP.touch(h)
        HP.untrack(h)
        self.assertEqual(HP.TIMING.live_count(), 0)

    def test_select_refused_while_live(self):
        HP._active = HP.TIMING
        HP.track(FakeHarness("t"))
        with self.assertRaises(RuntimeError):
            HP.select(HP.CORRECTNESS_NAME)
        _fresh(HP.TIMING)
        self.assertIs(HP.select(HP.CORRECTNESS_NAME), HP.CORRECTNESS)

    def test_probe_refuses_while_timing_live(self):
        HP._active = HP.TIMING
        HP.track(FakeHarness("t"))
        with self.assertRaises(RuntimeError):
            p5_today.probe(None, [], None)

    def test_timing_pool_pins_tracked_harness_correctness_does_not(self):
        pinned = []
        HP.TIMING.set_pinner(pinned.append)
        with self.assertRaises(ValueError):
            HP.CORRECTNESS.set_pinner(pinned.append)
        t, c = FakeHarness("t"), FakeHarness("c")
        t.proc = mock.Mock(pid=111)
        c.proc = mock.Mock(pid=222)
        HP.TIMING.track(t)
        HP.CORRECTNESS.track(c)
        self.assertEqual(pinned, [111])

    def test_generated_p5_today_pins_only_in_timing_pool(self):
        from xylem.chains_v2 import spec as S
        from xylem.chains_v2.generators import common as G
        p = G.plan(S.bundled_chains()["C1-vec-steer"])
        src = p5_today.generate(p, ["python"] * len(p.steps), "x").sources["chain_today.py"]
        self.assertIn("_xy_pin.pin_self() if _xy_pool.active().pinned else None", src)
        self.assertLess(src.index("_xy_pin.pin_self()"), src.index(".load("))


ECHO_ENV = [sys.executable, "-c",
            "import os, sys\n"
            "for line in sys.stdin:\n"
            "    if line.startswith('quit'): break\n"
            "    print('ok ' + os.environ.get('XYLEM_HARNESS_POOL', '-'), flush=True)\n"]


def _target(pool):
    return D.PipeTarget("python", list(ECHO_ENV), label=f"echo-{pool}", pool=pool, timeout_s=30)


class PipeTargetPools(unittest.TestCase):
    def test_child_env_names_its_pool(self):
        for pool in (D.TIMING_POOL, D.CORRECTNESS_POOL):
            with _target(pool) as t:
                self.assertEqual(t._reply_to("x\n"), [pool])

    def test_correctness_unpinned(self):
        with _target(D.CORRECTNESS_POOL) as t:
            self.assertIsNone(t.pinned_cpu)

    @unittest.skipUnless(os.name == "nt" and os.environ.get("XYLEM_BENCH2_NOPIN") != "1" and D.pin_choice() is not None,
                         "Windows pinning only")
    def test_timing_pinned(self):
        with _target(D.TIMING_POOL) as t:
            self.assertEqual(t.pinned_cpu, D.pin_choice())

    def test_timing_is_serial(self):
        with _target(D.TIMING_POOL):
            with self.assertRaises(D.HarnessError):
                _target(D.TIMING_POOL).start()
        with _target(D.TIMING_POOL):  # slot came back on close
            pass

    def test_pools_do_not_contend(self):
        """3 correctness harnesses live + 1 timing harness live at the same time; neither blocks the other."""
        corr = [_target(D.CORRECTNESS_POOL).start() for _ in range(D.CORRECTNESS_SLOTS)]
        try:
            with _target(D.TIMING_POOL) as t:  # the timing slot is free while correctness is full
                self.assertEqual(t._reply_to("x\n"), [D.TIMING_POOL])
                for c in corr:
                    self.assertEqual(c._reply_to("x\n"), [D.CORRECTNESS_POOL])
                # a 4th correctness harness waits for a correctness slot; it does not touch the timing slot
                started = threading.Event()
                fourth = _target(D.CORRECTNESS_POOL)
                th = threading.Thread(target=lambda: (fourth.start(), started.set()), daemon=True)
                th.start()
                self.assertFalse(started.wait(0.5))
                corr.pop().close()
                self.assertTrue(started.wait(30))
                corr.append(fourth)
                self.assertEqual(t._reply_to("x\n"), [D.TIMING_POOL])  # timing harness untouched throughout
        finally:
            for c in corr:
                c.close()
        # every slot is back
        cs = [_target(D.CORRECTNESS_POOL).start() for _ in range(D.CORRECTNESS_SLOTS)]
        for c in cs:
            c.close()

    def test_bad_pool_name(self):
        with self.assertRaises(ValueError):
            D.PipeTarget("python", ["x"], pool="both")

    def test_failed_start_frees_slot(self):
        bad = D.PipeTarget("python", ["definitely-not-a-real-exe-xylem"], pool=D.TIMING_POOL)
        with self.assertRaises(OSError):
            bad.start()
        with _target(D.TIMING_POOL):
            pass


if __name__ == "__main__":
    unittest.main()
