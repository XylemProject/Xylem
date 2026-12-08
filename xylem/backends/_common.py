"""Shared pipe-harness plumbing for the drop-in backends (Perl, PHP, F#).

Those three backends have no xylem/hasher/<lang>_caller.py. Each one writes
a small harness script under build/ and keeps one interpreter process per
loaded function, talking the same line protocol as the Ruby and Lua callers:

- Requests are tab-separated lines: `call<TAB>a0...`, `version`, or
  `bench<TAB>loops<TAB>ncases` followed by ncases arg lines.
- Values are tagged i:/f:/b:/s:/n:. Strings escape backslash, tab, newline
  and carriage return with a backslash. NaN, inf and -inf are spelled out.
- Replies are one line: `ok<TAB>value` or `err<TAB>message`.
- A multi-value result (Perl list, PHP array, F# tuple) replies
  `ok<TAB>m:<N><TAB>v1<TAB>...<TAB>vN`; the Python side decodes it with
  multivalue.decode_tagged into a list of scalar-decoded items.

This module is the one home for the Python side of that protocol: the value
codec, the subprocess wrapper (PipeHarness), and HarnessBackend, a
BackendAdapter base that owns the per-function process cache plus call()
and time(). Each backend keeps only what is language-specific: its harness
script, name rules, toolchain probe, load() checks, and values_equal().

The leading underscore keeps the registry from treating this module as a
backend (it only imports packages whose names don't start with "_").
"""
import atexit
import hashlib
import math
import os
import subprocess

from ..hasher import harness_pool, multivalue
from .base import BackendAdapter, Loaded

_UNESCAPE = {"\\": "\\", "t": "\t", "n": "\n", "r": "\r"}


def escape(text):
    return text.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r")


def unescape(text, label):
    out, chars = [], iter(text)
    for ch in chars:
        if ch == "\\":
            nxt = next(chars, "")
            if nxt not in _UNESCAPE:
                raise RuntimeError(f"bad escape in {label} reply: \\{nxt}")
            ch = _UNESCAPE[nxt]
        out.append(ch)
    return "".join(out)


def encode_arg(item, label):
    if item is None:
        return "n:"
    if isinstance(item, bool):
        return "b:true" if item else "b:false"
    if isinstance(item, int):
        return f"i:{item}"
    if isinstance(item, float):
        if math.isnan(item):
            return "f:nan"
        if math.isinf(item):
            return "f:inf" if item > 0 else "f:-inf"
        return f"f:{item!r}"
    if isinstance(item, str):
        return "s:" + escape(item)
    raise TypeError(f"Unsupported {label} arg type: {type(item).__name__}")


def decode_result(raw, label):
    tag, _colon, body = raw.partition(":")
    if tag == "n":
        return None
    if tag == "b":
        return body == "true"
    if tag == "i":
        return int(body)
    if tag == "f":
        value = float(body)
        return None if math.isnan(value) else value   # NaN -> None, like the other callers
    if tag == "s":
        return unescape(body, label)
    raise RuntimeError(f"{label} harness sent an unknown value tag: {raw}")


def harness_digest(data, version):
    """16-hex build-dir digest: the source bytes (plus anything else the
    caller appends) and the harness version, so a harness change never
    reuses an old build dir."""
    return hashlib.sha256(data + b"\0harness=" + version.encode()).hexdigest()[:16]


def write_script(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


class PipeHarness:
    """One long-lived harness process. stderr goes to log_path; request()
    writes lines and reads exactly one reply line."""

    def __init__(self, command, log_path, label, env=None, noise_prefix="[stdout] "):
        self.label = label
        self.noise_prefix = noise_prefix
        self.log_path = log_path
        harness_pool.make_room()
        self.log = open(log_path, "w", encoding="utf-8")
        self.proc = subprocess.Popen(
            command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.log,
            text=True, encoding="utf-8", bufsize=1, env=env,
        )

    def request(self, lines, skip_noise=False):
        """skip_noise: ignore (and log) any stdout line that is not an
        `ok`/`err` reply, for interpreters that print a banner first."""
        harness_pool.touch(self)
        if self.proc.poll() is not None:
            raise RuntimeError(f"{self.label} harness exited: {self._tail()}")
        try:
            self.proc.stdin.write("".join(line + "\n" for line in lines))
            self.proc.stdin.flush()
            reply = self.proc.stdout.readline()
            while skip_noise and reply and not reply.startswith(("ok\t", "err\t")):
                self.log.write(self.noise_prefix + reply)
                reply = self.proc.stdout.readline()
        except OSError as e:
            raise RuntimeError(f"{self.label} harness pipe failed: {e}")
        if not reply:
            self.proc.wait()
            raise RuntimeError(f"{self.label} harness exited: {self._tail()}")
        status, _tab, value = reply.rstrip("\r\n").partition("\t")
        if status != "ok":
            raise RuntimeError(value or reply.strip())
        return value

    def _tail(self):
        try:
            self.log.flush()
            with open(self.log_path, "r", encoding="utf-8", errors="replace") as handle:
                return handle.read()[-2000:].strip() or "no stderr"
        except OSError:
            return "no stderr"

    def close(self):
        harness_pool.untrack(self)
        try:
            if self.proc.poll() is None:
                self.proc.stdin.close()
                try:
                    self.proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    self.proc.kill()
        except OSError:
            pass
        try:
            self.log.close()
        except OSError:
            pass


class HarnessBackend(BackendAdapter):
    """BackendAdapter base for pipe-harness backends.

    Keeps one live harness per (abspath, function, arg_count), reused while
    the source's (mtime_ns, size) is unchanged and the process is alive.
    Subclasses implement find_toolchain() and load(); load() uses
    _reuse(), _work_dir() and _start(). Error labels use display_name.
    """

    def __init__(self):
        self._live = {}   # (path, function, arg_count) -> (ident, Loaded, PipeHarness)
        atexit.register(self._close_all)

    def _close_all(self):
        for _ident, _loaded, harness in list(self._live.values()):
            harness.close()
        self._live.clear()

    def _evict(self, key, harness):
        """harness_pool callback: drop this harness from the cache, then close it."""
        hit = self._live.get(key)
        if hit is not None and hit[2] is harness:
            del self._live[key]
        harness.close()

    def _reuse(self, resolved, function, arg_count):
        """Returns (key, ident, Loaded or None). A stale or dead harness is closed and dropped."""
        st = os.stat(resolved)
        ident = (st.st_mtime_ns, st.st_size)
        key = (resolved, function, arg_count)
        hit = self._live.get(key)
        if hit is not None:
            if hit[0] == ident and hit[2].proc.poll() is None:
                return key, ident, hit[1]
            hit[2].close()
            del self._live[key]
        return key, ident, None

    def _work_dir(self, function, digest, arg_count):
        safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function) or "fn"
        work_dir = os.path.join(os.getcwd(), "build", f"xylem_{self.language}_{safe}_{digest}_{arg_count}")
        os.makedirs(work_dir, exist_ok=True)
        return work_dir

    def _start(self, key, ident, path, function, arg_count, command, work_dir, *,
               env=None, noise_prefix="[stdout] ", skip_noise=False):
        """Start the harness, check it answers `version`, cache and return the handle."""
        label = self.display_name
        log_path = os.path.join(work_dir, f"harness_{os.getpid()}.stderr.log")
        harness = PipeHarness(command, log_path, label, env=env, noise_prefix=noise_prefix)
        harness_pool.track(harness, lambda: self._evict(key, harness))
        try:
            harness.request(["version"], skip_noise=skip_noise)
        except RuntimeError:
            harness.close()
            raise

        def fn(*args, _harness=harness):
            if harness_pool.evicted(_harness):
                # Evicted by the pool: reload (one process start) and call that.
                return self.load(path, function, arg_count).fn(*args)
            encoded = [encode_arg(item, label) for item in args]
            reply = _harness.request(["\t".join(["call"] + encoded)])
            return multivalue.decode_tagged(reply, lambda raw: decode_result(raw, label))

        loaded = Loaded(self.language, path, function, arg_count, fn)
        self._live[key] = (ident, loaded, harness)
        return loaded

    def call(self, loaded, args):
        return loaded.fn(*args)

    def time(self, loaded, cases, iterations=300):
        """Time calls only; interpreter startup and the pipe are excluded. The
        harness runs a warm-up pass, then `iterations` timed loops over all
        cases, and replies with microseconds per call."""
        if not cases:
            return None
        self.load(loaded.source_file, loaded.function_name, loaded.arg_count)
        harness = self._live[(os.path.abspath(loaded.source_file), loaded.function_name, loaded.arg_count)][2]
        lines = ["\t".join(encode_arg(item, self.display_name) for item in (case.get("args") or [])) for case in cases]
        us = harness.request([f"bench\t{iterations}\t{len(lines)}"] + lines)
        return round(float(us), 3)
