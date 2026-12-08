import atexit
import hashlib
import json
import math
import os
import stat
import subprocess

from . import harness_pool
from . import multivalue

# JavaScript runs on Node.js, not through ctypes. As with Go, each loaded
# function gets a small harness: one long-lived `node` process that reads one
# JSON line per call and writes one JSON line back. Timing runs inside the
# harness, so bench numbers exclude the pipe and process start, the same way
# C/Rust timing excludes ctypes encode.
#
# Source convention: a CommonJS or plain-script .js file with
# `// xylem:job` and `// xylem:function` markers. The function can be a
# top-level `function name(...)`, a top-level `const name = ...`, or
# `module.exports.name`. ES module syntax (`export function`, `import`) is not
# supported. JavaScript has no int/float split: every number is a double, so a
# whole-number result comes back as a Python int, the same as C double returns.
# `// xylem:returns optional_bool` maps 1/0/-1 to True/False/None, as in C,
# Rust, and Go. Args may be numbers, bools, strings, or None (passed as null).
# Multi-value results: return an array (`return [b, a];`). Each element is
# encoded like a scalar result and comes back as a Python list, compared item
# by item against the JSON list in the cases file.

_loaded = {}
_source_meta = {}
_resolve_cache = {}
_call_cache = {}
_node_name = None

_HARNESS_VERSION = "2"

# Non-finite numbers do not survive JSON. Both sides tag them.
_FLOAT_TAG = "__xylem_float__"

_HARNESS = r"""'use strict';
const fs = require('fs');
const path = require('path');
const readline = require('readline');

const TAG = '__xylem_float__';
const srcPath = process.argv[2];
const fnName = process.argv[3];

// Protocol lines go to the real stdout. Anything the function prints goes to
// stderr, not over the result.
const protocolWrite = process.stdout.write.bind(process.stdout);
console.log = console.error;
console.info = console.error;
console.debug = console.error;
process.stdout.write = process.stderr.write.bind(process.stderr);

function reply(obj) {
  protocolWrite(JSON.stringify(obj) + '\n');
}

function loadFunction() {
  const source = fs.readFileSync(srcPath, 'utf8');
  const module = { exports: {} };
  const localRequire = require('module').createRequire(srcPath);
  const body = source.replace(/^#!.*/, '') +
    '\n;return (typeof ' + fnName + ' === "function") ? ' + fnName + ' : undefined;';
  const found = new Function(
    'module', 'exports', 'require', '__filename', '__dirname', body
  )(module, module.exports, localRequire, srcPath, path.dirname(srcPath));
  if (typeof found === 'function') return found;
  const exported = module.exports && module.exports[fnName];
  if (typeof exported === 'function') return exported;
  if (typeof module.exports === 'function' && module.exports.name === fnName) return module.exports;
  throw new Error('JavaScript source has no function ' + fnName);
}

function decodeArg(value) {
  if (value !== null && typeof value === 'object' && TAG in value) {
    const s = value[TAG];
    if (s === 'NaN') return NaN;
    if (s === 'Infinity') return Infinity;
    if (s === '-Infinity') return -Infinity;
    throw new Error('bad float ' + s);
  }
  return value;
}

function encodeResult(value) {
  if (Array.isArray(value)) return value.map(encodeResult);
  if (value === undefined) return null;
  if (typeof value === 'number' && !Number.isFinite(value)) {
    if (Number.isNaN(value)) return null;
    return { [TAG]: value > 0 ? 'Infinity' : '-Infinity' };
  }
  if (typeof value === 'bigint') {
    if (value >= BigInt(Number.MIN_SAFE_INTEGER) && value <= BigInt(Number.MAX_SAFE_INTEGER)) return Number(value);
    throw new Error('BigInt result out of safe range');
  }
  return value;
}

let fn = null;
let loadError = null;
try {
  fn = loadFunction();
} catch (e) {
  loadError = e;
}

let sink = null;

function handle(req) {
  if (loadError) throw loadError;
  if (req.op === 'bench') {
    const prepared = (req.cases || []).map((args) => args.map(decodeArg));
    for (const args of prepared) sink = fn(...args);
    const loops = Math.max(1, req.loops | 0);
    const start = process.hrtime.bigint();
    for (let i = 0; i < loops; i++) {
      for (const args of prepared) sink = fn(...args);
    }
    const elapsed = Number(process.hrtime.bigint() - start);
    const n = Math.max(1, prepared.length);
    return elapsed / 1000 / (loops * n);
  }
  return encodeResult(fn(...(req.args || []).map(decodeArg)));
}

const rl = readline.createInterface({ input: process.stdin, terminal: false });
rl.on('line', (line) => {
  if (!line.trim()) return;
  try {
    reply({ ok: handle(JSON.parse(line)) });
  } catch (e) {
    reply({ error: String((e && e.stack) || e) });
  }
});
rl.on('close', () => process.exit(0));
"""


def _resolve_path(source_file: str) -> str:
    cwd = os.getcwd()
    key = (source_file, cwd)
    cached = _resolve_cache.get(key)
    if cached is not None:
        return cached
    resolved = os.path.abspath(source_file)
    _resolve_cache[key] = resolved
    return resolved


def _file_ident(path: str):
    st = os.stat(path)
    if not stat.S_ISREG(st.st_mode):
        raise FileNotFoundError(f"JavaScript source not found: {path}")
    return (st.st_mtime_ns, st.st_size)


def _cached_source(resolved: str, ident=None):
    """Return (text, digest) for a source file, cached by (path, mtime_ns, size)."""
    if ident is None:
        ident = _file_ident(resolved)
    hit = _source_meta.get(resolved)
    if hit is not None and hit[0] == ident:
        return hit[1], hit[2]
    with open(resolved, "rb") as handle:
        data = handle.read()
    hasher = hashlib.sha256()
    hasher.update(data)
    hasher.update(b"\0harness=")
    hasher.update(_HARNESS_VERSION.encode("ascii"))
    digest = hasher.hexdigest()[:16]
    text = data.decode("utf-8")
    _source_meta[resolved] = (ident, text, digest)
    return text, digest


def _returns_optional_bool(text: str) -> bool:
    for line in text.splitlines():
        if line.strip() == "// xylem:returns optional_bool":
            return True
    return False


def _encode_arg(item):
    if isinstance(item, float):
        if math.isnan(item):
            return {_FLOAT_TAG: "NaN"}
        if math.isinf(item):
            return {_FLOAT_TAG: "Infinity" if item > 0 else "-Infinity"}
    return item


def _decode_result(raw, kind: str):
    if isinstance(raw, list):
        return [_decode_result(item, kind) for item in raw]
    if isinstance(raw, dict) and _FLOAT_TAG in raw:
        raw = float(raw[_FLOAT_TAG])
    if kind == "optional_bool":
        if raw is None:
            return None
        value = int(raw)
        if value == 1:
            return True
        if value == 0:
            return False
        if value == -1:
            return None
        raise RuntimeError(f"optional_bool expected 1, 0, or -1, got {value}")
    if isinstance(raw, bool) or raw is None:
        return raw
    if isinstance(raw, (int, float)):
        result = float(raw)
        if math.isnan(result):
            return None
        if result.is_integer() and abs(result) < 2**53:
            return int(result)
        return result
    return raw


class _Harness:
    def __init__(self, node: str, harness_path: str, source_path: str,
                 function_name: str, log_path: str):
        self.log_path = log_path
        harness_pool.make_room()
        self.log = open(log_path, "w", encoding="utf-8")
        self.proc = subprocess.Popen(
            [node, harness_path, source_path, function_name],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=self.log,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )

    def request(self, payload: dict):
        harness_pool.touch(self)
        if self.proc.poll() is not None:
            raise RuntimeError(f"Node harness exited: {self._tail()}")
        try:
            self.proc.stdin.write(json.dumps(payload, allow_nan=False) + "\n")
            self.proc.stdin.flush()
            line = self.proc.stdout.readline()
        except OSError as e:
            raise RuntimeError(f"Node harness pipe failed: {e}")
        if not line:
            self.proc.wait()
            raise RuntimeError(f"Node harness exited: {self._tail()}")
        message = json.loads(line)
        if "error" in message:
            raise RuntimeError(message["error"])
        return message.get("ok")

    def _tail(self) -> str:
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


def _close_all():
    for entry in list(_loaded.values()):
        entry["harness"].close()


atexit.register(_close_all)


def _evict(live_key, harness):
    """harness_pool callback: forget this harness's cache entries, then close it."""
    entry = _loaded.get(live_key)
    if entry is not None and entry["harness"] is harness:
        del _loaded[live_key]
        for key, hit in list(_call_cache.items()):
            if hit[2] is entry["wrapper"]:
                del _call_cache[key]
    harness.close()


def js_values_equal(result, expected) -> bool:
    """Exact match for ints, bools, strings, and None; allow tiny float noise.

    Every JS number is a double, so this uses the same abs_tol as
    c_values_equal for double returns. Bools never match numbers. An array
    result is compared item by item against a list expectation.
    """
    return multivalue.compare(result, expected, _js_scalar_equal)


def _js_scalar_equal(result, expected) -> bool:
    if isinstance(result, bool) or isinstance(expected, bool):
        return result is expected
    if result == expected:
        return True
    if result is None or expected is None:
        return False
    try:
        return math.isclose(float(result), float(expected), rel_tol=0.0, abs_tol=1e-12)
    except (TypeError, ValueError):
        return False


def _write_harness(build_dir: str) -> str:
    digest = hashlib.sha256(_HARNESS.encode("utf-8")).hexdigest()[:8]
    harness_path = os.path.join(build_dir, f"xylem_js_harness_{_HARNESS_VERSION}_{digest}.cjs")
    if not os.path.isfile(harness_path):
        with open(harness_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(_HARNESS)
    return harness_path


def load_js(source_file: str, function_name: str, arg_count: int):
    """Start one Node harness and return a callable. Does not download Node."""
    if not source_file:
        raise FileNotFoundError(f"JavaScript source not found: {source_file}")
    resolved = _resolve_path(source_file)
    try:
        ident = _file_ident(resolved)
    except OSError:
        raise FileNotFoundError(f"JavaScript source not found: {source_file}")
    live_key = (resolved, function_name, arg_count)
    entry = _loaded.get(live_key)
    if entry is not None and entry["ident"] == ident:
        _call_cache[(source_file, function_name, arg_count)] = (resolved, ident, entry["wrapper"])
        return entry["wrapper"]
    text, digest = _cached_source(resolved, ident)
    if entry is not None and entry["digest"] == digest:
        entry["ident"] = ident
        _call_cache[(source_file, function_name, arg_count)] = (resolved, ident, entry["wrapper"])
        return entry["wrapper"]
    if entry is not None:
        entry["harness"].close()
        del _loaded[live_key]
    if not function_name.isidentifier():
        raise RuntimeError(f"Not a JavaScript function name: {function_name}")
    ret_kind = "optional_bool" if _returns_optional_bool(text) else "any"
    node = find_node()
    if not node:
        raise RuntimeError("JavaScript backend requested, no node on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    os.makedirs(build_dir, exist_ok=True)
    harness_path = _write_harness(build_dir)
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function_name) or "fn"
    log_path = os.path.join(build_dir, f"xylem_js_{safe}_{digest}_{arg_count}_{os.getpid()}.stderr.log")
    harness = _Harness(node, harness_path, resolved, function_name, log_path)
    harness_pool.track(harness, lambda: _evict(live_key, harness))

    def wrapper(*args, _harness=harness, _ret=ret_kind):
        if harness_pool.evicted(_harness):
            return call_js(source_file, function_name, list(args))
        encoded = [_encode_arg(item) for item in args]
        return _decode_result(_harness.request({"op": "call", "args": encoded}), _ret)

    _loaded[live_key] = {
        "ident": ident,
        "digest": digest,
        "wrapper": wrapper,
        "harness": harness,
        "ret_kind": ret_kind,
    }
    _call_cache[(source_file, function_name, arg_count)] = (resolved, ident, wrapper)
    return wrapper


def call_js(source_file: str, function_name: str, args: list):
    arg_count = len(args)
    hit = _call_cache.get((source_file, function_name, arg_count))
    if hit is not None:
        resolved, ident, wrapper = hit
        try:
            current = _file_ident(resolved)
        except OSError:
            current = None
        if current == ident:
            return wrapper(*args)
    fn = load_js(source_file, function_name, arg_count)
    return fn(*args)


def time_js(source_file: str, function_name: str, cases: list):
    """Time calls only. Process start, source load, and the pipe are not included.

    Arguments are decoded once inside the harness, every case runs once as
    warm-up, then the function is called in a loop there, matching time_go.
    """
    if not cases:
        return None
    arg_count = len(cases[0].get("args") or [])
    load_js(source_file, function_name, arg_count)
    entry = _loaded[(_resolve_path(source_file), function_name, arg_count)]
    prepared = [[_encode_arg(item) for item in (case.get("args") or [])] for case in cases]
    loops = 300
    us = entry["harness"].request({"op": "bench", "cases": prepared, "loops": loops})
    return round(float(us), 3)


def find_node():
    global _node_name
    if _node_name:
        return _node_name
    for name in ("node", "nodejs"):
        try:
            found = subprocess.run([name, "--version"], capture_output=True, text=True)
        except FileNotFoundError:
            continue
        if found.returncode == 0:
            _node_name = name
            return name
    return ""
