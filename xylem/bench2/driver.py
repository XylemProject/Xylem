"""bench2 driver: all timing policy in one place (v2 design §1-§5, §8).

Each backend implements one primitive in xylem/backends/<lang>/bench2_harness.<ext>, spoken over a line protocol
on stdin/stdout (the same for every backend, so the policy below is identical by construction):

    -> cases N A          followed by N lines of A space-separated floats (one case per line)
    <- ok
    -> call C             untimed probe of case C (0-based)
    <- ok W v1 .. vW      the W output floats, printed so they round-trip
    -> bench2 L           L passes over the case table, timed inside the language
    <- ok NS CK           elapsed ns and checksum (Tier N: integer, u64 wrapping sum of the IEEE-754 bits of every
                          output, JS/TS as two u32 halves; Tier I: float sum in fixed order)
    -> quit

Algorithm per (function, backend), v2 §2: correctness gate -> untimed probe -> warm-up (JIT: >= 2000 passes, >= 0.5 s
(.NET 1.0 s), last 3 batches within +-3 %, 30 s cap; else 100 passes) -> iteration scaling to ~200 ms per run -> 10
measured runs with the checksum gate on every run -> linearity gate (median of 3 runs at 2L over the median of the
10 runs at L, bounds 1.8-2.2) -> median + IQR per call, flags.

Per backend once per sweep (v2 §5): floor = identity fixture's median, canaries = heavy / light >= 16 (Tier N only).

CLI (smoke run, design A3):
    python -m xylem.bench2.driver smoke [--backends c,rust,...] [--quick] [--out DIR]
"""
from __future__ import annotations

import csv
import math
import os
import platform
import queue
import random
import statistics
import struct
import subprocess
import sys
import threading
import time
from dataclasses import dataclass, field

U64 = 0xFFFFFFFFFFFFFFFF


# --------------------------------------------------------------------------------------------------------------
# backend policy table (v2 §7)


@dataclass(frozen=True)
class Policy:
    tier: str  # "N" (compiled/JIT: exact integer checksum) | "I" (interpreted: float-sum checksum)
    fold: str  # "u64" | "u32x2" | "float"
    jit: bool
    warm_min_s: float
    mitigation: str  # dce_mitigation_used tag (SNIPPETS.md)


POLICY = {
    "c": Policy("N", "u64", False, 0.0, "asm-clobber+u64sum"),
    "cpp": Policy("N", "u64", False, 0.0, "asm-clobber+u64sum"),
    "rust": Policy("N", "u64", False, 0.0, "black_box+u64sum"),
    "zig": Policy("N", "u64", False, 0.0, "doNotOptimizeAway+u64sum"),
    "nim": Policy("N", "u64", False, 0.0, "volatile-args+u64sum"),
    "go": Policy("N", "u64", False, 0.0, "pkg-sink+noinline-opaque+u64sum"),
    "java": Policy("N", "u64", True, 0.5, "local-acc+volatile-end+u64sum"),
    "kotlin": Policy("N", "u64", True, 0.5, "local-acc+volatile-end+u64sum"),
    "csharp": Policy("N", "u64", True, 1.0, "noinline-opaque+volatile-end+u64sum"),
    "fsharp": Policy("N", "u64", True, 1.0, "noinline-opaque+volatile-end+u64sum"),
    "javascript": Policy("N", "u32x2", True, 0.5, "local-acc+global-end+u32x2sum"),
    "typescript": Policy("N", "u32x2", True, 0.5, "local-acc+global-end+u32x2sum"),
    "julia": Policy("N", "u64", True, 0.5, "noinline-opaque+ref-end+u64sum"),
    "dart": Policy("N", "u64", True, 0.5, "never-inline-opaque+toplevel-end+u64sum"),
    "python": Policy("I", "float", False, 0.0, "float-sum"),
    "lua": Policy("I", "float", False, 0.0, "float-sum"),
    "ruby": Policy("I", "float", False, 0.0, "float-sum"),
    "perl": Policy("I", "float", False, 0.0, "float-sum"),
    "php": Policy("I", "float", False, 0.0, "float-sum"),
    "elixir": Policy("I", "float", False, 0.0, "float-sum"),
}


@dataclass
class Config:
    target_ms: float = 200.0  # v2 §2: ~200 ms per measured run
    runs: int = 10
    jit_passes: int = 2000
    nonjit_passes: int = 100
    warm_cap_s: float = 30.0
    steady_tol: float = 0.03
    lin_lo: float = 1.8
    lin_hi: float = 2.2
    lin_runs: int = 3
    jit_min_invocations: int = 300
    floor_factor: float = 2.0
    canary_min: float = 16.0
    noisy: float = 0.10
    unstable: float = 2.0
    timeout_s: float = 600.0

    @classmethod
    def quick(cls) -> "Config":
        """For tests and smoke checks only: shorter runs, same gates."""
        return cls(target_ms=40.0, runs=5, jit_passes=2000, warm_cap_s=10.0)


# --------------------------------------------------------------------------------------------------------------
# checksums (v2 §3)


def bits64(x) -> int:
    if isinstance(x, bool):
        return int(x)
    if isinstance(x, int):
        return x & U64
    return struct.unpack("<Q", struct.pack("<d", float(x)))[0]


def flat(results) -> list:
    out = []
    for r in results:
        out.extend(r if isinstance(r, (list, tuple)) else [r])
    return out


def expected_u64(results, loops: int) -> int:
    return (loops * sum(bits64(v) for v in flat(results))) & U64


def expected_u32x2(results, loops: int) -> int:
    vals = [bits64(float(v)) for v in flat(results)]
    lo = (loops * sum(b & 0xFFFFFFFF for b in vals)) & 0xFFFFFFFF
    hi = (loops * sum(b >> 32 for b in vals)) & 0xFFFFFFFF
    return (hi << 32) | lo


EXACT_FLOAT_LIMIT = 2_000_000  # replicate the fixed-order float sum exactly up to this many adds


def expected_float(results, loops: int) -> tuple[float, float]:
    """(expected, rel_tol). Exact replication of the language's fixed-order adds when affordable; otherwise the
    closed form with a tolerance that covers the accumulated rounding (n adds -> n * 2^-53 relative)."""
    vals = [float(v) for v in flat(results)]
    n_adds = loops * len(vals)
    if n_adds <= EXACT_FLOAT_LIMIT:
        acc = 0.0
        for _ in range(loops):
            for v in vals:
                acc += v
        return acc, 1e-9
    return loops * math.fsum(vals), max(1e-9, n_adds * 2.0 ** -52)


def checksum_ok(policy: Policy, results, loops: int, got: str) -> bool | None:
    """True / False, or None (= n/a) when a probe result is NaN (payload bits don't survive the pipe)."""
    if any(isinstance(v, float) and math.isnan(v) for v in flat(results)):
        return None
    if policy.fold == "float":
        want, tol = expected_float(results, loops)
        g = parse_float(got)
        return math.isfinite(g) and math.isclose(g, want, rel_tol=tol, abs_tol=1e-300)
    g = int(got) & U64
    want = expected_u32x2(results, loops) if policy.fold == "u32x2" else expected_u64(results, loops)
    return g == want


def parse_float(s: str) -> float:
    t = s.strip().lower()
    if "nan" in t:
        return float("nan")
    if "inf" in t:
        return float("-inf") if t.startswith("-") else float("inf")
    return float(t)


# --------------------------------------------------------------------------------------------------------------
# statistics


def quartiles(xs: list) -> tuple[float, float, float]:
    """(Q1, median, Q3), inclusive method (statistics.quantiles 'inclusive')."""
    if len(xs) == 1:
        return xs[0], xs[0], xs[0]
    q = statistics.quantiles(xs, n=4, method="inclusive")
    return q[0], statistics.median(xs), q[2]


def stability(median_ns: float, iqr_ns: float, cfg: Config) -> str:
    if iqr_ns > cfg.unstable * median_ns:
        return "unstable"
    if iqr_ns > cfg.noisy * median_ns:
        return "noisy"
    return "stable"


# --------------------------------------------------------------------------------------------------------------
# run environment (v2 §6): one fixed logical CPU on the fastest core class, High priority
#
# Why it matters on this laptop: the i7-13700HX is hybrid (P- and E-cores). Unpinned, Windows moved a busy harness
# thread to an E-core a few seconds into a measurement, and per-call time jumped ~2.7x mid-row (seen 2026-12-08:
# Java identity, runs 1-11 at 1.41 ns/call, then 3.7 ns/call). Pinning keeps every run of a row on one core type.


def _performance_cpus() -> list:
    """Logical CPU indices (group 0) of the highest EfficiencyClass cores, in order. [] if unknown / not Windows."""
    if os.name != "nt":
        return []
    import ctypes
    from ctypes import wintypes
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    fn = k32.GetLogicalProcessorInformationEx
    fn.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.POINTER(wintypes.DWORD)]
    fn.restype = wintypes.BOOL
    size = wintypes.DWORD(0)
    fn(0, None, ctypes.byref(size))  # RelationProcessorCore = 0
    buf = ctypes.create_string_buffer(size.value)
    if not fn(0, buf, ctypes.byref(size)):
        return []
    raw, off, cores = buf.raw, 0, []
    while off < size.value:
        rel, sz = struct.unpack_from("<II", raw, off)
        eff = raw[off + 9]
        group_count = struct.unpack_from("<H", raw, off + 30)[0]
        if rel == 0 and group_count:
            mask, group = struct.unpack_from("<QH", raw, off + 32)
            if group == 0:
                cores.append((eff, [i for i in range(64) if mask >> i & 1]))
        off += sz
    if not cores:
        return []
    top = max(e for e, _ in cores)
    return [cpus[0] for e, cpus in cores if e == top]


def pin_choice() -> int | None:
    """The logical CPU harnesses run on: first logical CPU of the 2nd fastest-class core (core 0 takes most
    interrupts), else of the first. Override with XYLEM_BENCH2_CPU."""
    env = os.environ.get("XYLEM_BENCH2_CPU")
    if env:
        return int(env)
    cpus = _performance_cpus()
    return cpus[1] if len(cpus) > 1 else (cpus[0] if cpus else None)


def pin_process(pid: int, cpu: int | None) -> bool:
    """Single-CPU affinity + HIGH_PRIORITY_CLASS for a running process (Windows). False if not applied."""
    if os.name != "nt" or cpu is None:
        return False
    import ctypes
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.OpenProcess.restype = ctypes.c_void_p
    k32.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k32.CloseHandle.argtypes = [ctypes.c_void_p]
    h = k32.OpenProcess(0x0200 | 0x0400, False, pid)  # PROCESS_SET_INFORMATION | PROCESS_QUERY_INFORMATION
    if not h:
        return False
    try:
        ok = bool(k32.SetProcessAffinityMask(h, 1 << cpu))
        ok = bool(k32.SetPriorityClass(h, 0x00000080)) and ok  # HIGH_PRIORITY_CLASS
        return ok
    finally:
        k32.CloseHandle(h)


# --------------------------------------------------------------------------------------------------------------
# pipe target


class HarnessError(RuntimeError):
    pass


# Harness pools (Chasen 2026-12-08, task 2026-12-08-1625). Two separate pools of harness processes:
#   TIMING_POOL       exactly 1 live timing harness at a time, pinned to pin_choice() (children inherit that CPU;
#                     chains_v2/child_pinning.py repairs any that don't). A second timing harness while one is live
#                     is an error, not a wait: timing is serial.
#   CORRECTNESS_POOL  up to CORRECTNESS_SLOTS live harnesses at once, unpinned, for untimed pre-timing checks
#                     (chains_v2.runner.integrity). Extra starts wait for a slot.
# The pools have separate slots, so a correctness harness never takes or blocks the timing slot and vice versa.
# The child process gets XYLEM_HARNESS_POOL=<pool>, which picks the matching hasher/harness_pool.py pool inside it.
TIMING_POOL = "timing"
CORRECTNESS_POOL = "correctness"
CORRECTNESS_SLOTS = 3
_POOL_SLOTS = {TIMING_POOL: threading.BoundedSemaphore(1),
               CORRECTNESS_POOL: threading.BoundedSemaphore(CORRECTNESS_SLOTS)}


class PipeTarget:
    """One harness process = one function on one backend (fresh process per file, v2 §6).

    pool: TIMING_POOL (default: bench2 is the timing driver) or CORRECTNESS_POOL; see _POOL_SLOTS above."""

    def __init__(self, backend: str, cmd: list, cwd: str | None = None, label: str = "", env: dict | None = None,
                 log_path: str | None = None, timeout_s: float = 600.0, pool: str = TIMING_POOL):
        if pool not in _POOL_SLOTS:
            raise ValueError(f"pool must be {TIMING_POOL!r} or {CORRECTNESS_POOL!r}, not {pool!r}")
        self.backend, self.cmd, self.cwd, self.label = backend, cmd, cwd, label or backend
        self.env, self.log_path, self.timeout_s = env, log_path, timeout_s
        self.pool = pool
        self.proc = None
        self.pinned_cpu = None
        self._slot = False
        self._q: queue.Queue = queue.Queue()
        self._log = None

    def _take_slot(self):
        sem = _POOL_SLOTS[self.pool]
        if self.pool == TIMING_POOL:
            if not sem.acquire(blocking=False):
                raise HarnessError(f"{self.label}: another timing harness is live (timing pool is serial, 1 at a time)")
        else:
            sem.acquire()
        self._slot = True

    def _free_slot(self):
        if self._slot:
            self._slot = False
            _POOL_SLOTS[self.pool].release()

    def start(self):
        self._take_slot()
        try:
            self._log = open(self.log_path, "ab") if self.log_path else subprocess.DEVNULL
            env = dict(self.env if self.env is not None else os.environ, XYLEM_HARNESS_POOL=self.pool)
            self.proc = subprocess.Popen(self.cmd, cwd=self.cwd, env=env, stdin=subprocess.PIPE,
                                         stdout=subprocess.PIPE, stderr=self._log, bufsize=0)
        except BaseException:
            if self._log not in (None, subprocess.DEVNULL):
                self._log.close()
            self._free_slot()
            raise
        self.pinned_cpu = None
        if self.pool == TIMING_POOL and os.environ.get("XYLEM_BENCH2_NOPIN") != "1":
            cpu = pin_choice()
            if pin_process(self.proc.pid, cpu):
                self.pinned_cpu = cpu
        threading.Thread(target=self._reader, daemon=True).start()
        return self

    def _reader(self):
        for line in iter(self.proc.stdout.readline, b""):
            self._q.put(line.decode("utf-8", "replace").rstrip("\r\n"))
        self._q.put(None)

    def _send(self, text: str):
        try:
            self.proc.stdin.write(text.encode())
            self.proc.stdin.flush()
        except OSError as e:
            raise HarnessError(f"{self.label}: harness pipe closed ({e})")

    def _reply(self) -> list:
        try:
            line = self._q.get(timeout=self.timeout_s)
        except queue.Empty:
            self.kill()
            raise HarnessError(f"{self.label}: timeout after {self.timeout_s} s")
        if line is None:
            raise HarnessError(f"{self.label}: harness exited (rc={self.proc.poll()}), see {self.log_path}")
        f = line.split()
        if not f or f[0] != "ok":
            raise HarnessError(f"{self.label}: {line}")
        return f[1:]

    def set_cases(self, cases: list):
        for c in cases:
            for v in c:
                if not math.isfinite(float(v)):
                    raise ValueError("bench2 inputs must be finite")
        arity = len(cases[0]) if cases else 0
        body = "".join(" ".join(repr(float(v)) for v in c) + "\n" for c in cases)
        self._send(f"cases {len(cases)} {arity}\n" + body)
        self._reply()

    def call(self, i: int) -> list:
        f = self._reply_to(f"call {i}\n")
        w = int(f[0])
        return [parse_float(x) for x in f[1:1 + w]]

    def bench2(self, loops: int) -> tuple[int, str]:
        f = self._reply_to(f"bench2 {int(loops)}\n")
        return int(f[0]), f[1]

    def _reply_to(self, text: str) -> list:
        self._send(text)
        return self._reply()

    def kill(self):
        if self.proc and self.proc.poll() is None:
            if os.name == "nt":
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(self.proc.pid)], capture_output=True)
            else:
                self.proc.kill()

    def close(self):
        try:
            self._close_process()
        finally:
            self._free_slot()  # the pool slot comes back even if shutdown fails

    def _close_process(self):
        if self.proc and self.proc.poll() is None:
            try:
                self._send("quit\n")
                self.proc.wait(timeout=10)
            except (HarnessError, subprocess.TimeoutExpired):
                self.kill()
        if self.proc:
            try:
                self.proc.stdin.close()  # EOF: every harness exits on it
            except OSError:
                pass
            try:
                self.proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.kill()
                self.proc.wait(timeout=10)
            try:
                self.proc.stdout.close()
            except OSError:
                pass
        if self._log not in (None, subprocess.DEVNULL):
            self._log.close()

    def __enter__(self):
        return self.start()

    def __exit__(self, *exc):
        self.close()


# --------------------------------------------------------------------------------------------------------------
# measurement (v2 §2)


@dataclass
class Row:
    function: str
    backend: str
    result: str = "error"  # timed | fail | dce_suspect | nonlinear | error | timeout
    median_ns: float | None = None
    iqr_ns: float | None = None
    iterations: int = 0
    warmup_iterations: int = 0
    dce_mitigation_used: str = ""
    stable_flag: str = ""
    floor_ns: float | None = None
    floor_flag: str = ""
    checksum_ok: object = None  # True | False | None (n/a)
    linear_ratio: float | None = None
    warmup_steady: bool | None = None
    canary_ok: object = None  # True | False | None (Tier I: recorded, not gating)
    drift_flag: str = ""
    runs_ns: list = field(default_factory=list)
    loops: int = 0
    ncases: int = 0
    file: str = ""
    job: str = ""
    runtime_version: str = ""
    sweep_id: str = ""
    order_index: int = 0
    timestamp: str = ""
    detail: str = ""
    probe: list = field(default_factory=list)

    def gates(self) -> dict:
        """Per-gate pass/fail flags (task 1031): timed, checksum_ok, linear, canary_ok, not at_floor, not unstable."""
        return {
            "timed": self.result == "timed",
            "checksum_ok": self.checksum_ok is not False,
            "linear": self.linear_ratio is not None and self.result != "nonlinear",
            "canary_ok": self.canary_ok is not False,
            "not_at_floor": self.floor_flag == "above_floor",  # no measured floor -> can't rank
            "not_unstable": self.stable_flag != "unstable",
        }

    @property
    def ranked(self) -> bool:
        return all(self.gates().values())


def measure(target: PipeTarget, cases: list, policy: Policy, cfg: Config | None = None, function: str = "",
            expected: list | None = None, tol: dict | None = None, log=None) -> Row:
    """Measure one started target. `expected` (per-case flat output lists) turns on the correctness gate."""
    cfg = cfg or Config()
    row = Row(function=function, backend=target.backend, dce_mitigation_used=policy.mitigation, ncases=len(cases),
              timestamp=time.strftime("%Y-%m-%dT%H:%M:%S%z"))
    say = log or (lambda *_: None)
    try:
        target.set_cases(cases)
        probe = [target.call(i) for i in range(len(cases))]
        row.probe = probe
        if expected is not None:  # correctness gate
            t = tol or {"rel": 1e-9, "abs": 1e-12}
            for i, (g, w) in enumerate(zip(probe, expected)):
                if len(g) != len(w) or any(abs(a - b) > t["abs"] + t["rel"] * abs(b) for a, b in zip(g, w)):
                    row.result, row.detail = "fail", f"case {i}: got {g}, want {w}"
                    return row
        n = len(cases)

        def ck_gate(loops, ck):
            ok = checksum_ok(policy, probe, loops, ck)
            if ok is False:
                raise _Dce(f"checksum {ck} at loops={loops}")
            return ok

        # warm-up (discarded)
        warm_calls = 0
        if policy.jit:
            t_start = time.perf_counter()
            batch = max(1, math.ceil(200 / n))
            per_call = []
            passes = 0
            steady = False
            # Many short invocations first, so the JIT optimises bench2 at function entry (invocation counters), not
            # only via on-stack replacement inside one long call. Deno/V8 swapped OSR code (1.35 ns/call) for entry
            # code (2.25 ns/call) only after a few more invocations, mid-measurement (smoke 2026-12-08).
            for _ in range(cfg.jit_min_invocations):
                ns, ck = target.bench2(1)
                ck_gate(1, ck)
                passes += 1
                warm_calls += n
            while True:
                ns, ck = target.bench2(batch)
                ck_gate(batch, ck)
                passes += batch
                warm_calls += batch * n
                per_call.append(ns / (batch * n))
                if ns < 20e6:
                    batch *= 2  # grow toward ~20 ms batches so the steady test compares like with like
                wall = time.perf_counter() - t_start
                last = per_call[-3:]
                steady = len(last) == 3 and \
                    max(abs(x - statistics.median(last)) for x in last) <= cfg.steady_tol * statistics.median(last)
                if passes >= cfg.jit_passes and wall >= policy.warm_min_s and steady:
                    break
                if wall >= cfg.warm_cap_s:
                    break
            row.warmup_steady = steady
        else:
            ns, ck = target.bench2(cfg.nonjit_passes)
            ck_gate(cfg.nonjit_passes, ck)
            warm_calls = cfg.nonjit_passes * n
            per_call = [ns / (cfg.nonjit_passes * n)]
        row.warmup_iterations = warm_calls

        # iteration scaling (discarded)
        loops = max(1, math.ceil(10_000 / n)) if per_call[-1] < 1000 else 100
        for _ in range(40):
            ns, ck = target.bench2(loops)
            ck_gate(loops, ck)
            if ns < 1e6:
                loops *= 10
                continue
            if ns > 1e9 and loops > 1:
                loops = max(1, loops // 10)
                continue
            loops = max(1, round(loops * cfg.target_ms * 1e6 / ns))
            break
        row.loops = loops
        row.iterations = loops * n

        # JIT settle at the measured batch length (discarded). The steady rule above runs on ~20 ms batches; V8 under
        # Deno went through further tier changes only on long calls (smoke 2026-12-08: 2.25 -> 6.6 -> 1.35 ->
        # 2.25 ns/call, then flat), so the same +-3 % / 3-batch rule is applied again at `loops`, inside the cap.
        if policy.jit:
            t_start, seq = time.perf_counter(), []
            while True:
                ns, ck = target.bench2(loops)
                ck_gate(loops, ck)
                row.warmup_iterations += loops * n
                seq.append(ns)
                last = seq[-3:]
                settled = len(last) == 3 and \
                    max(abs(x - statistics.median(last)) for x in last) <= cfg.steady_tol * statistics.median(last)
                if settled or time.perf_counter() - t_start >= cfg.warm_cap_s:
                    row.warmup_steady = bool(row.warmup_steady) and settled
                    break

        # measurement
        runs, oks = [], []
        for _ in range(cfg.runs):
            ns, ck = target.bench2(loops)
            oks.append(ck_gate(loops, ck))
            runs.append(ns)
        row.runs_ns = runs
        row.checksum_ok = None if any(o is None for o in oks) else True

        # linearity (not part of the runs): median of `lin_runs` runs at 2L over the median of the measured runs at L.
        # v2 §4 specifies one L/2L pair; a single sample made the gate fire on one-off OS hiccups (smoke run
        # 2026-12-08: ratios of 3-5x on rows whose 10 runs were stable), so the medians are compared instead.
        # Same 1.8-2.2 bounds, same meaning: doubling the loops must double the time.
        doubles = []
        for _ in range(cfg.lin_runs):
            b, ck2 = target.bench2(2 * loops)
            ck_gate(2 * loops, ck2)
            doubles.append(b)
        a = statistics.median(runs)
        row.linear_ratio = round(statistics.median(doubles) / a, 4) if a > 0 else None

        q1, med, q3 = quartiles(runs)
        row.median_ns = med / (loops * n)
        row.iqr_ns = (q3 - q1) / (loops * n)
        row.stable_flag = stability(row.median_ns, row.iqr_ns, cfg)
        lin_ok = row.linear_ratio is not None and cfg.lin_lo <= row.linear_ratio <= cfg.lin_hi
        row.result = "timed" if lin_ok else "nonlinear"
        say(f"{row.backend:10s} {function:28s} {row.median_ns:12.3f} ns/call  iqr {row.iqr_ns:.3f}  "
            f"lin {row.linear_ratio}  {row.stable_flag}")
    except _Dce as e:
        row.result, row.checksum_ok, row.detail = "dce_suspect", False, str(e)
    except HarnessError as e:
        row.result, row.detail = ("timeout" if "timeout" in str(e) else "error"), str(e)
    return row


class _Dce(Exception):
    pass


# --------------------------------------------------------------------------------------------------------------
# floors and canaries (v2 §5)


FIXTURES = ("identity", "light", "heavy")
FIXTURE_CASES = [[0.5], [1.25], [-3.0], [7.75]]  # opaque inputs for the fixtures


@dataclass
class BackendBaseline:
    backend: str
    floor_ns: float | None
    light_ns: float | None
    heavy_ns: float | None
    canary_ratio: float | None
    canary_ok: object  # True | False | None (Tier I: recorded only)
    rows: list

    @property
    def ok(self) -> bool:
        return self.floor_ns is not None and self.canary_ok is not False


def canary_verdict(policy: Policy, light_ns, heavy_ns, cfg: Config):
    if light_ns is None or heavy_ns is None or light_ns <= 0:
        return None, (False if policy.tier == "N" else None)
    ratio = heavy_ns / light_ns
    if policy.tier == "I":
        return ratio, None
    return ratio, ratio >= cfg.canary_min


def apply_baseline(row: Row, base: BackendBaseline, cfg: Config):
    row.floor_ns = base.floor_ns
    row.canary_ok = base.canary_ok
    if row.median_ns is not None and base.floor_ns is not None:
        row.floor_flag = "at_floor" if row.median_ns < cfg.floor_factor * base.floor_ns else "above_floor"
    elif row.median_ns is not None:
        row.floor_flag = "no_floor"
    return row


# --------------------------------------------------------------------------------------------------------------
# output (v2 §8)


CSV_COLUMNS = ["function", "backend", "median_ns", "iqr_ns", "iterations", "warmup_iterations", "dce_mitigation_used",
               "stable_flag", "result", "floor_ns", "floor_flag", "checksum_ok", "linear_ratio", "warmup_steady",
               "canary_ok", "drift_flag", "runs_ns", "loops", "ncases", "file", "job", "runtime_version", "sweep_id",
               "order_index", "timestamp", "ranked", "gates_failed", "detail"]


def _cell(v):
    if v is None:
        return "n/a"
    if isinstance(v, float):
        return f"{v:.4f}"
    if isinstance(v, list):
        return ";".join(str(x) for x in v)
    return str(v)


def row_dict(r: Row) -> dict:
    d = {c: getattr(r, c, None) for c in CSV_COLUMNS}
    d["ranked"] = r.ranked
    d["gates_failed"] = ",".join(k for k, v in r.gates().items() if not v)
    return d


def write_csv(rows: list, path: str):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        w.writeheader()
        for r in rows:
            w.writerow({k: _cell(v) for k, v in row_dict(r).items()})


def markdown(rows: list, baselines: dict, env: dict) -> str:
    out = ["# bench2 report", "", "Environment: " + ", ".join(f"{k}={v}" for k, v in env.items()), "",
           "## Per-backend floor and canaries", "",
           "| backend | tier | floor ns/call | light | heavy | heavy/light | canary |", "|---|---|---:|---:|---:|---:|---|"]
    for b, base in baselines.items():
        p = POLICY[b]
        out.append(f"| {b} | {p.tier} | {_cell(base.floor_ns)} | {_cell(base.light_ns)} | {_cell(base.heavy_ns)} | "
                   f"{_cell(base.canary_ratio)} | {'ok' if base.canary_ok else ('recorded (Tier I)' if base.canary_ok is None else 'FAIL')} |")
    out += ["", "## Rows", "",
            "| function | backend | result | median ns | IQR ns | stable | floor | checksum | linear | canary | warm-up steady | ranked | failed gates |",
            "|---|---|---|---:|---:|---|---|---|---:|---|---|---|---|"]
    for r in rows:
        d = row_dict(r)
        out.append(f"| {r.function} | {r.backend} | {r.result} | {_cell(r.median_ns)} | {_cell(r.iqr_ns)} | "
                   f"{r.stable_flag} | {r.floor_flag} | {_cell(r.checksum_ok)} | {_cell(r.linear_ratio)} | "
                   f"{_cell(r.canary_ok)} | {_cell(r.warmup_steady)} | {d['ranked']} | {d['gates_failed']} |")
    out += ["", "Ranked = timed, checksum_ok, linear, canary_ok, not at_floor, not unstable (v2 §8). "
            "Rows outside that set are listed, never ranked. Numbers are not citable before Chasen's review.", ""]
    return "\n".join(out)


def environment() -> dict:
    env = {"python": platform.python_version(), "os": platform.platform(), "cpu": platform.processor(),
           "logical_cpus": os.cpu_count(),
           "pinned_cpu": "off" if os.environ.get("XYLEM_BENCH2_NOPIN") == "1" else pin_choice(),
           "performance_cpus": ",".join(map(str, _performance_cpus())) or "n/a"}
    if os.name == "nt":
        try:
            r = subprocess.run(["powercfg", "/getactivescheme"], capture_output=True, text=True, timeout=10)
            env["power_scheme"] = r.stdout.strip().split("(")[-1].rstrip(") ").strip() or "?"
        except Exception:  # noqa: BLE001
            env["power_scheme"] = "?"
    return env


# --------------------------------------------------------------------------------------------------------------
# smoke run: inc() + fixtures on every backend with a port (A3 evidence)


def run_backend(backend: str, port: str | None, fn: str | None, cases: list, cfg: Config, sweep_id: str,
                log=print, build_dir: str | None = None) -> tuple:
    from . import langs
    policy = POLICY[backend]
    rows = []
    fixture_rows = {}
    gone = langs.missing_runtime(backend)
    if gone:  # optional runtime not installed: list the backend as skipped, never crash the sweep
        why = f"skipped: {gone} not on PATH"
        log(f"{backend:10s} {why}")
        skipped = [Row(function=f"xylem_bench_{fx}", backend=backend, result="error", detail=why, sweep_id=sweep_id)
                   for fx in FIXTURES]
        if port:
            skipped.append(Row(function=fn or "?", backend=backend, result="error", detail=why, sweep_id=sweep_id,
                               file=os.path.relpath(port, langs.REPO_ROOT).replace("\\", "/")))
        base = BackendBaseline(backend, None, None, None, None, False if policy.tier == "N" else None, skipped[:3])
        return base, skipped[3:]
    for fx in FIXTURES:
        try:
            with langs.target(backend, fixture=fx, arity=1, build_dir=build_dir, timeout_s=cfg.timeout_s) as t:
                r = measure(t, FIXTURE_CASES, policy, cfg, function=f"xylem_bench_{fx}", log=log)
        except Exception as e:  # build failure etc.
            r = Row(function=f"xylem_bench_{fx}", backend=backend, result="error", detail=str(e)[:500])
            log(f"{backend:10s} xylem_bench_{fx}: ERROR {str(e)[:300]}")
        r.sweep_id = sweep_id
        fixture_rows[fx] = r
    ok = lambda r: r.median_ns if r.result == "timed" else None  # noqa: E731
    ratio, canary = canary_verdict(policy, ok(fixture_rows["light"]), ok(fixture_rows["heavy"]), cfg)
    base = BackendBaseline(backend, ok(fixture_rows["identity"]), ok(fixture_rows["light"]), ok(fixture_rows["heavy"]),
                           ratio, canary, list(fixture_rows.values()))
    for r in fixture_rows.values():
        r.canary_ok = canary
        r.floor_ns = base.floor_ns
    if port:
        try:
            with langs.target(backend, port=port, fn=fn, arity=len(cases[0]), build_dir=build_dir,
                              timeout_s=cfg.timeout_s) as t:
                r = measure(t, cases, policy, cfg, function=fn, log=log,
                            expected=[[c[0] + 1.0] for c in cases] if fn and fn.startswith("inc") else None)
        except Exception as e:
            r = Row(function=fn or "?", backend=backend, result="error", detail=str(e)[:500])
            log(f"{backend:10s} {fn}: ERROR {str(e)[:300]}")
        r.file, r.sweep_id = os.path.relpath(port, langs.REPO_ROOT).replace("\\", "/"), sweep_id
        apply_baseline(r, base, cfg)
        rows.append(r)
    return base, rows


def smoke(backends: list | None, cfg: Config, out_dir: str, job: str = "xylem:math.inc", seed: int = 20261208):
    from . import langs
    os.makedirs(out_dir, exist_ok=True)
    sweep_id = time.strftime("smoke-%Y%m%d-%H%M%S")
    backends = backends or langs.LAPTOP_BACKENDS
    order = list(backends)
    random.Random(seed).shuffle(order)  # v2 §6: randomised order, seed recorded
    cases = [[0.0], [5.0], [-1.0], [-10.0], [0.5], [99.0]]  # the port's own inc cases
    env = environment()
    env.update({"seed": seed, "sweep_id": sweep_id, "order": ",".join(order), "target_ms": cfg.target_ms,
                "runs": cfg.runs})
    baselines, rows, all_rows = {}, [], []
    log_lines = []

    def log(msg):
        print(msg, flush=True)
        log_lines.append(msg)

    for i, b in enumerate(order):
        port = langs.port_path(b, job)
        fn = langs.port_function(b, port) if port else None
        ver = langs.runtime_version(b)
        log(f"== {b} ({ver}) port={os.path.basename(port) if port else '-'} fn={fn}")
        base, r = run_backend(b, port, fn, cases, cfg, sweep_id, log=log)
        baselines[b] = base
        for x in base.rows + r:
            x.runtime_version, x.order_index, x.job = ver, i, (job if x in r else "")
        rows += r
        all_rows += base.rows + r
    baselines = {b: baselines[b] for b in sorted(baselines)}
    all_rows.sort(key=lambda r: (r.backend, r.function))
    write_csv(all_rows, os.path.join(out_dir, "bench_v2_results.csv"))
    with open(os.path.join(out_dir, "BENCHMARK_V2_REPORT.md"), "w", encoding="utf-8") as f:
        f.write(markdown(all_rows, baselines, env))
    return baselines, rows, all_rows, log_lines


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(prog="python -m xylem.bench2.driver")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("smoke", help="inc() + floor/canary fixtures on every backend with a port")
    s.add_argument("--backends", default="")
    s.add_argument("--quick", action="store_true")
    s.add_argument("--out", default=os.path.join("build", "bench2", "smoke"))
    a = ap.parse_args(argv)
    cfg = Config.quick() if a.quick else Config()
    bl, rows, all_rows, _ = smoke([b for b in a.backends.split(",") if b] or None, cfg, a.out)
    print()
    print(f"{'backend':10s} {'floor':>9s} {'light':>9s} {'heavy':>9s} {'h/l':>7s} canary   inc ns/call  result  gates")
    for b, base in bl.items():
        r = next((x for x in rows if x.backend == b), None)
        print(f"{b:10s} {_cell(base.floor_ns):>9s} {_cell(base.light_ns):>9s} {_cell(base.heavy_ns):>9s} "
              f"{_cell(base.canary_ratio):>7s} {str(base.canary_ok):6s}   "
              f"{_cell(r.median_ns) if r else '-':>10s}  {r.result if r else '-'}  "
              f"{','.join(k for k, v in r.gates().items() if not v) if r else ''}")
    bad = [x for x in all_rows if x.result not in ("timed",)]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
