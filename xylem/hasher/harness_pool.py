"""Process-wide cap on live harness processes.

Every pipe-harness caller (Go, JS, TS, Java, Kotlin, C#, Dart, Elixir, Julia,
Lua, Nim, Ruby, and the Perl/PHP/F# backends via backends/_common.py) keeps a
long-lived runtime process per loaded function. Those used to be closed only
at exit, so `hash-dir` over hundreds of files kept hundreds of runtimes alive.

This module keeps at most `limit()` of them open across all languages, in
least-recently-used order:

- make_room() runs right before a harness starts its process. It evicts the
  oldest harnesses until a new one fits under the cap.
- track(harness, on_evict) registers the started harness. on_evict must drop
  the caller's cache entry for it and close it.
- touch(harness) runs on each request and marks it most recently used.
- untrack(harness) runs from close(), so a closed harness never counts.

An evicted harness is marked with `xylem_evicted = True`. A wrapper that still
holds it reloads through the caller's normal load path on its next call, so
code that keeps a handle across many other loads still works. It pays one
process start.

The cap is XYLEM_MAX_HARNESSES (default 3, minimum 1).
"""
import os
import threading
from collections import OrderedDict

DEFAULT_LIMIT = 3

_lock = threading.RLock()
_live = OrderedDict()   # id(harness) -> (harness, on_evict)
_peak = 0


def limit() -> int:
    try:
        return max(1, int(os.environ.get("XYLEM_MAX_HARNESSES", DEFAULT_LIMIT)))
    except ValueError:
        return DEFAULT_LIMIT


def _evict_down_to(size: int):
    victims = []
    with _lock:
        while len(_live) > size:
            _key, (harness, on_evict) = _live.popitem(last=False)
            harness.xylem_evicted = True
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


def make_room():
    """Evict least-recently-used harnesses so one more fits under the cap."""
    _evict_down_to(limit() - 1)


def track(harness, on_evict=None):
    """Register a started harness as the most recently used one."""
    global _peak
    harness.xylem_evicted = False
    with _lock:
        _live[id(harness)] = (harness, on_evict)
        _live.move_to_end(id(harness))
        _peak = max(_peak, len(_live))
    _evict_down_to(limit())


def touch(harness):
    with _lock:
        if id(harness) in _live:
            _live.move_to_end(id(harness))


def untrack(harness):
    with _lock:
        hit = _live.get(id(harness))
        if hit is not None and hit[0] is harness:
            del _live[id(harness)]


def evicted(harness) -> bool:
    return bool(getattr(harness, "xylem_evicted", False))


def live_count() -> int:
    with _lock:
        return len(_live)


def peak_count() -> int:
    with _lock:
        return _peak
