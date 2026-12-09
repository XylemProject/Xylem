"""Caps on live harness processes: two separate pools, one for correctness and one for timing.

Every pipe-harness caller (Go, JS, TS, Java, Kotlin, C#, Dart, Elixir, Julia,
Lua, Nim, Ruby, and the Perl/PHP/F# backends via backends/_common.py) keeps a
long-lived runtime process per loaded function. Those used to be closed only
at exit, so `hash-dir` over hundreds of files kept hundreds of runtimes alive.

Each pool keeps at most `limit()` of them open, in least-recently-used order.

Two pools (Chasen 2026-12-08, task 2026-12-08-1625):

- CORRECTNESS: every untimed path (hash-dir, verify, the P5-today probe,
  chain integrity checks). Up to XYLEM_MAX_HARNESSES live (default 3, min 1).
  Not pinned.
- TIMING: the timed P5-today dispatch inside a bench2 timing harness. Its own
  cap, XYLEM_TIMING_MAX_HARNESSES (default 3, min 1, the same as before the
  split). Pinned: once a pinner is set (chains_v2/child_pinning.pin_self), every
  harness the pool tracks is pinned to the timing CPU, including one restarted
  after an eviction.

The pools share nothing: separate locks, LRU lists, caps and counters. A harness
tracked in one pool is never evicted by the other.

A process uses one pool. It starts on the pool named by XYLEM_HARNESS_POOL
("correctness" by default; bench2 sets "timing" for timing harnesses and
"correctness" for correctness harnesses, see bench2/driver.PipeTarget).
select() switches only while the current pool has no live harnesses.

Module-level API (unchanged; it acts on the active pool):

- make_room() runs right before a harness starts its process. It evicts the
  oldest harnesses until a new one fits under the cap.
- track(harness, on_evict) registers the started harness. on_evict must drop
  the caller's cache entry for it and close it.
- touch(harness) runs on each request and marks it most recently used.
- untrack(harness) runs from close(), so a closed harness never counts.

touch() and untrack() go to the pool the harness was tracked in.

An evicted harness is marked with `xylem_evicted = True`. A wrapper that still
holds it reloads through the caller's normal load path on its next call, so
code that keeps a handle across many other loads still works. It pays one
process start.
"""
import os
import threading
from collections import OrderedDict

DEFAULT_LIMIT = 3
CORRECTNESS_NAME = "correctness"
TIMING_NAME = "timing"


def _env_limit(var: str) -> int:
    try:
        return max(1, int(os.environ.get(var, DEFAULT_LIMIT)))
    except ValueError:
        return DEFAULT_LIMIT


class HarnessPool:
    """One LRU-capped set of live harnesses. Pools never touch each other's harnesses."""

    def __init__(self, name: str, limit_env: str, pinned: bool):
        self.name = name
        self.limit_env = limit_env
        self.pinned = pinned
        self._lock = threading.RLock()
        self._live = OrderedDict()   # id(harness) -> (harness, on_evict)
        self._peak = 0
        self._evictions = 0
        self._pinner = None          # callable(pid) -> bool, timing pool only

    def limit(self) -> int:
        return _env_limit(self.limit_env)

    def set_pinner(self, pinner):
        """Timing pool: `pinner(pid)` puts a harness process on the timing CPU. None turns it off."""
        if not self.pinned and pinner is not None:
            raise ValueError(f"the {self.name} pool is not pinned")
        self._pinner = pinner

    def _evict_down_to(self, size: int):
        victims = []
        with self._lock:
            while len(self._live) > size:
                _key, (harness, on_evict) = self._live.popitem(last=False)
                harness.xylem_evicted = True
                self._evictions += 1
                victims.append((harness, on_evict))
        # Callbacks run outside the lock: they close processes and may take a moment.
        for harness, on_evict in victims:
            try:
                if on_evict is not None:
                    on_evict()
                else:
                    harness.close()
            except Exception:
                try:
                    harness.close()
                except Exception:
                    pass

    def make_room(self):
        """Evict least-recently-used harnesses so one more fits under the cap."""
        self._evict_down_to(self.limit() - 1)

    def track(self, harness, on_evict=None):
        """Register a started harness as the most recently used one."""
        harness.xylem_evicted = False
        harness.xylem_pool = self
        with self._lock:
            self._live[id(harness)] = (harness, on_evict)
            self._live.move_to_end(id(harness))
            self._peak = max(self._peak, len(self._live))
        if self._pinner is not None:
            pid = getattr(getattr(harness, "proc", None), "pid", None)
            if pid is not None:
                try:
                    self._pinner(pid)
                except Exception:
                    pass
        self._evict_down_to(self.limit())

    def touch(self, harness):
        with self._lock:
            if id(harness) in self._live:
                self._live.move_to_end(id(harness))

    def untrack(self, harness):
        with self._lock:
            hit = self._live.get(id(harness))
            if hit is not None and hit[0] is harness:
                del self._live[id(harness)]

    def holds(self, harness) -> bool:
        with self._lock:
            hit = self._live.get(id(harness))
            return hit is not None and hit[0] is harness

    def live_count(self) -> int:
        with self._lock:
            return len(self._live)

    def peak_count(self) -> int:
        with self._lock:
            return self._peak

    def eviction_count(self) -> int:
        with self._lock:
            return self._evictions


CORRECTNESS = HarnessPool(CORRECTNESS_NAME, "XYLEM_MAX_HARNESSES", pinned=False)
TIMING = HarnessPool(TIMING_NAME, "XYLEM_TIMING_MAX_HARNESSES", pinned=True)
POOLS = {CORRECTNESS_NAME: CORRECTNESS, TIMING_NAME: TIMING}

_select_lock = threading.Lock()


def _initial_pool() -> HarnessPool:
    name = os.environ.get("XYLEM_HARNESS_POOL", CORRECTNESS_NAME).strip().lower() or CORRECTNESS_NAME
    if name not in POOLS:
        raise ValueError(f"XYLEM_HARNESS_POOL={name!r}: expected one of {sorted(POOLS)}")
    return POOLS[name]


_active = _initial_pool()


def active() -> HarnessPool:
    return _active


def select(name: str) -> HarnessPool:
    """Make `name` this process's pool. Refused while the current pool still has live harnesses, so a process
    never has harnesses in both pools."""
    global _active
    pool = POOLS[name]
    with _select_lock:
        if pool is not _active and _active.live_count():
            raise RuntimeError(f"harness_pool: can't switch to {name!r} with {_active.live_count()} live "
                               f"harness(es) in the {_active.name!r} pool")
        _active = pool
    return pool


def _owner(harness) -> HarnessPool:
    return getattr(harness, "xylem_pool", None) or _active


# ---- module-level API (unchanged for callers) -----------------------------------------------------------------


def limit() -> int:
    return _active.limit()


def make_room():
    _active.make_room()


def track(harness, on_evict=None):
    _active.track(harness, on_evict)


def touch(harness):
    _owner(harness).touch(harness)


def untrack(harness):
    _owner(harness).untrack(harness)


def evicted(harness) -> bool:
    return bool(getattr(harness, "xylem_evicted", False))


def live_count() -> int:
    return _active.live_count()


def peak_count() -> int:
    return _active.peak_count()
