import atexit
import hashlib
import json
import math
import os
import re
import stat
import subprocess

from . import harness_pool
from . import multivalue

# Go does not load through ctypes the way C and Rust do. A c-shared Go DLL
# needs cgo (a C compiler) and starts one Go runtime per DLL, and hash-dir would
# load many of them into one Python process. Instead each loaded function gets a
# small Go harness executable built with CGO_ENABLED=0. It stays running and
# answers one JSON line per call. Timing runs inside the harness, so bench
# numbers exclude the pipe, the same way C/Rust timing excludes ctypes encode.
#
# Source convention: the .go file holds the function as a top-level
# `func name(a, b float64) float64`, with no `func main`. The package clause is
# rewritten to `package main` in the build copy. Supported types: int32, int,
# int64, float32, float64, bool. `// xylem:returns optional_bool` on an int
# return selects the tri-state (1 true, 0 false, -1 None), as in C and Rust.
#
# Multi-value results: Go's native multiple results,
# `func swap(a, b float64) (float64, float64) { return b, a }` (named results
# such as `(x, y float64)` too), each of a supported type. The harness packs
# them into a small struct (so the bench sink stays one variable) and replies
# with a JSON array; the result comes back as a Python list, compared item by
# item. optional_bool is refused on a multi-value return.

_loaded = {}
_source_meta = {}
_resolve_cache = {}
_call_cache = {}
_go_name = None

_HARNESS_VERSION = "3"   # 2: adaptive >= 50 ms bench loop; 3: multi-value results

_GO_TYPES = {
    "int32": "int",
    "int": "int",
    "int64": "int",
    "float32": "float",
    "float64": "float",
    "bool": "bool",
}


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
        raise FileNotFoundError(f"Go source not found: {path}")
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


def _split_params(raw: str):
    """Go params: `a, b float64, n int` -> ["float64", "float64", "int"]."""
    parts = [part.strip() for part in raw.split(",") if part.strip()]
    types = []
    pending = 0
    for part in parts:
        bits = part.split()
        if len(bits) >= 2:
            types.extend([bits[-1]] * (pending + 1))
            pending = 0
        else:
            pending += 1
    if pending:
        raise RuntimeError(f"Go parameter list has names without a type: ({raw})")
    return types


def _split_results(raw: str):
    """Go result list inside the parens: `float64, float64` or `x, y float64`."""
    parts = [part.strip() for part in raw.split(",") if part.strip()]
    if parts and all(len(part.split()) == 1 for part in parts):
        return parts
    return _split_params(raw)


def parse_go_signature(text: str, function_name: str, arg_count: int):
    """Return (ret_kind, ret_type, arg_types) from the Go func declaration.

    For a multi-value return, ret_type is the list of result types and
    ret_kind the list of their kinds.
    """
    pattern = re.compile(
        r"^func\s+" + re.escape(function_name) + r"\s*\(([^)]*)\)\s*([^{]*)\{",
        re.MULTILINE,
    )
    match = pattern.search(text)
    if match is None:
        raise RuntimeError(f"Go source has no top-level func {function_name}")
    arg_types = _split_params(match.group(1))
    ret_type = match.group(2).strip()
    multi = ret_type.startswith("(") and ret_type.endswith(")")
    if multi:
        ret_type = _split_results(ret_type[1:-1])
        if len(ret_type) == 1:
            ret_type, multi = ret_type[0], False
    ret_types = ret_type if multi else [ret_type]
    for go_type in arg_types + ret_types:
        if go_type not in _GO_TYPES:
            raise RuntimeError(f"Unsupported Go signature type: {go_type or '(none)'}")
    if len(arg_types) != arg_count:
        raise RuntimeError(
            f"Go func has {len(arg_types)} parameters, but {arg_count} were provided"
        )
    if multi:
        ret_kind = [_GO_TYPES[go_type] for go_type in ret_types]
    else:
        ret_kind = _GO_TYPES[ret_type]
    for line in text.splitlines():
        if line.strip() == "// xylem:returns optional_bool":
            if multi:
                raise RuntimeError("optional_bool is not supported on a Go multi-value return")
            if ret_kind != "int":
                raise RuntimeError("optional_bool needs an int return in Go")
            ret_kind = "optional_bool"
            break
    return ret_kind, ret_type, arg_types


def _go_arg(index: int, go_type: str) -> str:
    kind = _GO_TYPES[go_type]
    reader = {"int": "xylemInt", "float": "xylemFloat", "bool": "xylemBool"}[kind]
    return (
        f"\t{{\n\t\tv, err := {reader}(raw[{index}])\n"
        f"\t\tif err != nil {{\n\t\t\treturn p, err\n\t\t}}\n"
        f"\t\tp.a{index} = {go_type}(v)\n\t}}\n"
    )


def _go_format(ret_type, var: str = "r") -> str:
    if isinstance(ret_type, list):
        items = ' + "," + '.join(_go_format(t, f"r.r{i}") for i, t in enumerate(ret_type))
        return f'"[" + {items} + "]"'
    kind = _GO_TYPES[ret_type]
    if kind == "bool":
        return f"strconv.FormatBool(bool({var}))"
    if kind == "float":
        return f"xylemFormatFloat(float64({var}))"
    return f"strconv.FormatInt(int64({var}), 10)"


_HARNESS = """package main

import (
	"bufio"
	"encoding/json"
	"fmt"
	"math"
	"os"
	"strconv"
	"time"
)

type xylemRequest struct {
	Op    string              `json:"op"`
	Args  []json.RawMessage   `json:"args"`
	Cases [][]json.RawMessage `json:"cases"`
	Loops int                 `json:"loops"`
}

func xylemFloat(raw json.RawMessage) (float64, error) {
	var s string
	if json.Unmarshal(raw, &s) == nil {
		switch s {
		case "NaN":
			return math.NaN(), nil
		case "Inf":
			return math.Inf(1), nil
		case "-Inf":
			return math.Inf(-1), nil
		}
		return 0, fmt.Errorf("bad float %q", s)
	}
	var f float64
	err := json.Unmarshal(raw, &f)
	return f, err
}

func xylemInt(raw json.RawMessage) (int64, error) {
	var i int64
	err := json.Unmarshal(raw, &i)
	return i, err
}

func xylemBool(raw json.RawMessage) (bool, error) {
	var b bool
	err := json.Unmarshal(raw, &b)
	return b, err
}

func xylemFormatFloat(f float64) string {
	if math.IsNaN(f) {
		return "null"
	}
	if math.IsInf(f, 1) {
		return "Infinity"
	}
	if math.IsInf(f, -1) {
		return "-Infinity"
	}
	return strconv.FormatFloat(f, 'g', -1, 64)
}

type xylemArgs struct {
@FIELDS@}

func xylemPrepare(raw []json.RawMessage) (xylemArgs, error) {
	var p xylemArgs
	if len(raw) != @COUNT@ {
		return p, fmt.Errorf("expected @COUNT@ args, got %d", len(raw))
	}
@PREPARE@	return p, nil
}

@RESULT_DECL@func xylemInvoke(p xylemArgs) @RET@ {
@INVOKE@
}

var xylemSink @RET@

func xylemCall(raw []json.RawMessage) (out string, err error) {
	defer func() {
		if rec := recover(); rec != nil {
			err = fmt.Errorf("panic: %v", rec)
		}
	}()
	p, err := xylemPrepare(raw)
	if err != nil {
		return "", err
	}
	r := xylemInvoke(p)
	return @FORMAT@, nil
}

func xylemBench(cases [][]json.RawMessage, loops int) (out string, err error) {
	defer func() {
		if rec := recover(); rec != nil {
			err = fmt.Errorf("panic: %v", rec)
		}
	}()
	prepared := make([]xylemArgs, 0, len(cases))
	for _, raw := range cases {
		p, err := xylemPrepare(raw)
		if err != nil {
			return "", err
		}
		prepared = append(prepared, p)
	}
	for _, p := range prepared {
		xylemSink = xylemInvoke(p)
	}
	if loops < 1 {
		loops = 1
	}
	// Adaptive: the Windows clock behind time.Now ticks coarsely, so a fixed
	// 300-loop batch of a trivial function reads 0. Grow the loop count until
	// one timed batch lasts at least xylemTargetNs, then divide.
	var elapsed time.Duration
	for {
		start := time.Now()
		for i := 0; i < loops; i++ {
			for _, p := range prepared {
				xylemSink = xylemInvoke(p)
			}
		}
		elapsed = time.Since(start)
		if elapsed.Nanoseconds() >= xylemTargetNs || loops >= xylemMaxLoops {
			break
		}
		next := loops * 2
		if ns := elapsed.Nanoseconds(); ns > 0 {
			if scaled := int(float64(loops) * 1.2 * float64(xylemTargetNs) / float64(ns)); scaled > next {
				next = scaled
			}
		}
		if next > xylemMaxLoops {
			next = xylemMaxLoops
		}
		loops = next
	}
	n := len(prepared)
	if n < 1 {
		n = 1
	}
	us := float64(elapsed.Nanoseconds()) / 1000.0 / float64(loops*n)
	return strconv.FormatFloat(us, 'g', -1, 64), nil
}

const xylemTargetNs = 50000000
const xylemMaxLoops = 1 << 30

func main() {
	protocol := os.Stdout
	// Anything the function prints goes to stderr, not over the result.
	os.Stdout = os.Stderr
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(protocol)
	for {
		line, readErr := in.ReadBytes('\\n')
		if len(line) > 0 {
			var req xylemRequest
			var result string
			err := json.Unmarshal(line, &req)
			if err == nil {
				if req.Op == "bench" {
					result, err = xylemBench(req.Cases, req.Loops)
				} else {
					result, err = xylemCall(req.Args)
				}
			}
			if err != nil {
				msg, _ := json.Marshal(err.Error())
				fmt.Fprintf(out, "{\\"error\\": %s}\\n", msg)
			} else {
				fmt.Fprintf(out, "{\\"ok\\": %s}\\n", result)
			}
			out.Flush()
		}
		if readErr != nil {
			return
		}
	}
}
"""


def _harness_source(function_name: str, ret_type: str, arg_types: list) -> str:
    fields = "".join(f"\ta{i} {go_type}\n" for i, go_type in enumerate(arg_types))
    prepare = "".join(_go_arg(i, go_type) for i, go_type in enumerate(arg_types))
    call = ", ".join(f"p.a{i}" for i in range(len(arg_types)))
    if isinstance(ret_type, list):
        names = ", ".join(f"r{i}" for i in range(len(ret_type)))
        result_decl = (
            "type xylemResult struct {\n"
            + "".join(f"\tr{i} {t}\n" for i, t in enumerate(ret_type))
            + "}\n\n"
        )
        ret = "xylemResult"
        invoke = f"\t{names} := {function_name}({call})\n\treturn xylemResult{{{names}}}"
    else:
        result_decl = ""
        ret = ret_type
        invoke = f"\treturn {function_name}({call})"
    return (
        _HARNESS.replace("@FIELDS@", fields)
        .replace("@PREPARE@", prepare)
        .replace("@COUNT@", str(len(arg_types)))
        .replace("@RESULT_DECL@", result_decl)
        .replace("@INVOKE@", invoke)
        .replace("@RET@", ret)
        .replace("@FUNCTION@", function_name)
        .replace("@CALL@", call)
        .replace("@FORMAT@", _go_format(ret_type))
    )


def _encode_arg(item, kind: str):
    if kind == "float":
        if item is None:
            return "NaN"
        value = float(item)
        if math.isnan(value):
            return "NaN"
        if math.isinf(value):
            return "Inf" if value > 0 else "-Inf"
        return value
    if item is None:
        raise TypeError("None arg is only supported on float Go backends")
    if kind == "bool":
        return bool(item)
    return int(item)


def _decode_result(raw, kind):
    if isinstance(kind, list):
        if not isinstance(raw, list) or len(raw) != len(kind):
            raise RuntimeError(f"Go harness sent {raw!r} for a {len(kind)}-value result")
        return [_decode_result(item, k) for item, k in zip(raw, kind)]
    if kind == "optional_bool":
        value = int(raw)
        if value == 1:
            return True
        if value == 0:
            return False
        if value == -1:
            return None
        raise RuntimeError(f"optional_bool expected 1, 0, or -1, got {value}")
    if kind == "bool":
        return bool(raw)
    if kind == "float":
        if raw is None:
            return None
        result = float(raw)
        if math.isnan(result):
            return None
        if result.is_integer() and abs(result) < 2**53:
            return int(result)
        return result
    return int(raw)


class _Harness:
    def __init__(self, exe_path: str, log_path: str):
        self.log_path = log_path
        harness_pool.make_room()
        self.log = open(log_path, "w", encoding="utf-8")
        self.proc = subprocess.Popen(
            [exe_path],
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
            raise RuntimeError(f"Go harness exited: {self._tail()}")
        try:
            self.proc.stdin.write(json.dumps(payload, allow_nan=False) + "\n")
            self.proc.stdin.flush()
            line = self.proc.stdout.readline()
        except OSError as e:
            raise RuntimeError(f"Go harness pipe failed: {e}")
        if not line:
            self.proc.wait()
            raise RuntimeError(f"Go harness exited: {self._tail()}")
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


def go_values_equal(result, expected) -> bool:
    """Exact match for ints, bools, and None; allow tiny float noise.
    A multi-value result (a list) is compared item by item."""
    return multivalue.compare(result, expected, _go_scalar_equal)


def _go_scalar_equal(result, expected) -> bool:
    if result == expected:
        return True
    if result is None or expected is None:
        return False
    try:
        return math.isclose(float(result), float(expected), rel_tol=0.0, abs_tol=1e-12)
    except (TypeError, ValueError):
        return False


def load_go(source_file: str, function_name: str, arg_count: int):
    """Build once and return a callable. Does not download a toolchain."""
    if not source_file:
        raise FileNotFoundError(f"Go source not found: {source_file}")
    resolved = _resolve_path(source_file)
    try:
        ident = _file_ident(resolved)
    except OSError:
        raise FileNotFoundError(f"Go source not found: {source_file}")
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
    ret_kind, ret_type, arg_types = parse_go_signature(text, function_name, arg_count)
    if re.search(r"^func\s+main\s*\(", text, re.MULTILINE):
        raise RuntimeError("Go source must not define func main; the harness supplies it")
    go = find_go()
    if not go:
        raise RuntimeError("Go backend requested, no go on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function_name) or "fn"
    work_dir = os.path.join(build_dir, f"xylem_go_{safe}_{digest}_{arg_count}")
    os.makedirs(work_dir, exist_ok=True)
    body = re.sub(r"^package\s+\w+", "package main", text, count=1, flags=re.MULTILINE)
    with open(os.path.join(work_dir, "xylem_src.go"), "w", encoding="utf-8") as handle:
        handle.write(body)
    with open(os.path.join(work_dir, "xylem_main.go"), "w", encoding="utf-8") as handle:
        handle.write(_harness_source(function_name, ret_type, arg_types))
    with open(os.path.join(work_dir, "go.mod"), "w", encoding="utf-8") as handle:
        handle.write("module xylemgo\n\ngo 1.18\n")
    # Never empty: without a suffix the output path equals work_dir, so go build
    # writes inside the directory and running work_dir fails (Permission denied).
    exe_suffix = ".exe" if os.name == "nt" else ".bin"
    exe_path = os.path.join(build_dir, f"xylem_go_{safe}_{digest}_{arg_count}{exe_suffix}")
    env = dict(os.environ)
    env["CGO_ENABLED"] = "0"
    command = [go, "build", "-trimpath", "-o", exe_path, "."]
    built = subprocess.run(command, capture_output=True, text=True, cwd=work_dir, env=env)
    if built.returncode != 0:
        # Windows may lock a prior executable; fall back to a unique output path.
        exe_path = os.path.join(build_dir, f"xylem_go_{safe}_{digest}_{arg_count}_{os.getpid()}{exe_suffix}")
        command = [go, "build", "-trimpath", "-o", exe_path, "."]
        built = subprocess.run(command, capture_output=True, text=True, cwd=work_dir, env=env)
        if built.returncode != 0:
            raise RuntimeError((built.stderr or built.stdout or "Go build failed").strip())
    harness = _Harness(exe_path, exe_path + ".stderr.log")
    harness_pool.track(harness, lambda: _evict(live_key, harness))
    arg_kinds = [_GO_TYPES[go_type] for go_type in arg_types]

    def wrapper(*args, _harness=harness, _kinds=arg_kinds, _ret=ret_kind):
        if harness_pool.evicted(_harness):
            return call_go(source_file, function_name, list(args))
        encoded = [_encode_arg(item, kind) for item, kind in zip(args, _kinds)]
        return _decode_result(_harness.request({"op": "call", "args": encoded}), _ret)

    _loaded[live_key] = {
        "ident": ident,
        "digest": digest,
        "wrapper": wrapper,
        "harness": harness,
        "ret_kind": ret_kind,
        "arg_kinds": arg_kinds,
    }
    _call_cache[(source_file, function_name, arg_count)] = (resolved, ident, wrapper)
    return wrapper


def call_go(source_file: str, function_name: str, args: list):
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
    fn = load_go(source_file, function_name, arg_count)
    return fn(*args)


def time_go(source_file: str, function_name: str, cases: list):
    """Time calls only. Build, process start, and the pipe are not included.

    Arguments are converted once inside the harness, then the function is
    called in a loop there; every result goes to a package-level sink. The
    harness starts at 300 loops and grows the count until one timed batch
    lasts >= 50 ms (time.Now is coarse on Windows). Microseconds per call,
    6 decimals, so a ~1 ns call does not round to 0.
    """
    if not cases:
        return None
    arg_count = len(cases[0].get("args") or [])
    load_go(source_file, function_name, arg_count)
    entry = _loaded[(_resolve_path(source_file), function_name, arg_count)]
    kinds = entry["arg_kinds"]
    prepared = []
    for case in cases:
        args = case.get("args") or []
        prepared.append([_encode_arg(item, kind) for item, kind in zip(args, kinds)])
    loops = 300
    us = entry["harness"].request({"op": "bench", "cases": prepared, "loops": loops})
    return round(float(us), 6)


def find_go():
    global _go_name
    if _go_name:
        return _go_name
    try:
        found = subprocess.run(["go", "version"], capture_output=True, text=True)
    except FileNotFoundError:
        return ""
    if found.returncode == 0:
        _go_name = "go"
        return "go"
    return ""
