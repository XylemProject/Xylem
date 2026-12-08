import hashlib
import math
import os
import re
import stat
import subprocess
import time

from . import multivalue

# Zig builds a C-ABI shared library with no runtime and no C compiler, so it
# loads through ctypes like C and Rust. The function must be `export fn`.
# Argument and return types come from the declaration. Supported types:
# i32/c_int, i64/c_longlong/isize, f32/c_float, f64/c_double, bool.
# `// xylem:returns optional_bool` on an integer return selects the tri-state
# (1 true, 0 false, -1 None), as in C and Rust.
#
# Multi-value results: Zig has no multiple returns, and an export fn must use
# the C ABI, so return an `extern struct` by value whose fields are supported
# scalar types, declared in the same file:
#     const Vec2 = extern struct { x: f64, y: f64 };
#     export fn swap(a: f64, b: f64) Vec2 { return .{ .x = b, .y = a }; }
# The struct maps to a ctypes.Structure restype; its fields, in declaration
# order, come back as a Python list, compared item by item.

_loaded = {}
_source_meta = {}
_resolve_cache = {}
_call_cache = {}
_zig_name = None

# ReleaseFast matches C -O2 and Rust -O for bench. Include it in the digest so
# stale builds at another mode are not reused.
_ZIG_OPT = "ReleaseFast"

_ZIG_TYPES = {
    "i32": "int",
    "c_int": "int",
    "i64": "int64",
    "c_longlong": "int64",
    "isize": "isize",
    "f32": "float",
    "c_float": "float",
    "f64": "double",
    "c_double": "double",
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
        raise FileNotFoundError(f"Zig source not found: {path}")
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
    hasher.update(b"\0opt=")
    hasher.update(_ZIG_OPT.encode("ascii"))
    digest = hasher.hexdigest()[:16]
    text = data.decode("utf-8")
    _source_meta[resolved] = (ident, text, digest)
    return text, digest


def _extern_struct_fields(text: str, type_name: str):
    """Field types of `const Name = extern struct { a: f64, b: f64 };`, in order.

    Only a plain extern struct of scalar fields is a multi-value return; any
    other non-scalar return type is refused as before.
    """
    match = re.search(
        r"\bconst\s+" + re.escape(type_name) + r"\s*=\s*extern\s+struct\s*\{([^{}]*)\}",
        text,
    )
    if match is None:
        raise RuntimeError(f"Unsupported Zig signature type: {type_name}")
    types = []
    for part in match.group(1).split(","):
        part = part.strip()
        if not part:
            continue
        if ":" not in part:
            raise RuntimeError(f"Zig struct field has no type: {part}")
        types.append(part.split(":", 1)[1].split("=", 1)[0].strip())
    if not types:
        raise RuntimeError(f"Zig struct {type_name} has no fields")
    return types


def parse_zig_signature(text: str, function_name: str, arg_count: int):
    """Return (ret_kind, arg_kinds) from `export fn name(a: f64, b: f64) f64`."""
    pattern = re.compile(
        r"\bexport\s+fn\s+" + re.escape(function_name)
        + r"\s*\(([^)]*)\)\s*(?:callconv\([^)]*\)\s*)?([A-Za-z_][A-Za-z0-9_]*)"
    )
    match = pattern.search(text)
    if match is None:
        raise RuntimeError(f"Zig source has no export fn {function_name}")
    arg_types = []
    for part in match.group(1).split(","):
        part = part.strip()
        if not part:
            continue
        if ":" not in part:
            raise RuntimeError(f"Zig parameter has no type: {part}")
        arg_types.append(part.split(":", 1)[1].strip())
    ret_type = match.group(2)
    struct_fields = None
    if ret_type not in _ZIG_TYPES:
        struct_fields = _extern_struct_fields(text, ret_type)
    for zig_type in arg_types + (struct_fields or [ret_type]):
        if zig_type not in _ZIG_TYPES:
            raise RuntimeError(f"Unsupported Zig signature type: {zig_type}")
    if len(arg_types) != arg_count:
        raise RuntimeError(
            f"Zig fn has {len(arg_types)} parameters, but {arg_count} were provided"
        )
    if struct_fields is not None:
        ret_kind = [_ZIG_TYPES[zig_type] for zig_type in struct_fields]
    else:
        ret_kind = _ZIG_TYPES[ret_type]
    for line in text.splitlines():
        if line.strip() == "// xylem:returns optional_bool":
            if struct_fields is not None:
                raise RuntimeError("optional_bool is not supported on a Zig struct return")
            if ret_kind not in ("int", "int64", "isize"):
                raise RuntimeError("optional_bool needs an integer return in Zig")
            ret_kind = "optional_bool"
            break
    return ret_kind, [_ZIG_TYPES[zig_type] for zig_type in arg_types]


def _ctype(kind):
    import ctypes
    if isinstance(kind, list):
        return type("XylemZigResult", (ctypes.Structure,),
                    {"_fields_": [(f"f{i}", _ctype(k)) for i, k in enumerate(kind)]})
    if kind == "double":
        return ctypes.c_double
    if kind == "float":
        return ctypes.c_float
    if kind == "bool":
        return ctypes.c_bool
    if kind == "int64":
        return ctypes.c_longlong
    if kind == "isize":
        return ctypes.c_ssize_t
    # int and optional_bool both use c_int
    return ctypes.c_int


def _encode_arg(item, kind: str):
    if kind in ("double", "float"):
        if item is None:
            return float("nan")
        return float(item)
    if item is None:
        raise TypeError("None arg is only supported on float Zig backends")
    if kind == "bool":
        return bool(item)
    return int(item)


def _decode_result(raw, kind):
    if isinstance(kind, list):
        return [_decode_result(getattr(raw, f"f{i}"), k) for i, k in enumerate(kind)]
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
    if kind in ("double", "float"):
        result = float(raw)
        if math.isnan(result):
            return None
        if result.is_integer() and abs(result) < 2**53:
            return int(result)
        return result
    return int(raw)


def zig_values_equal(result, expected) -> bool:
    """Exact match for ints, bools, and None; allow tiny float noise.
    A struct result (a list here) is compared item by item."""
    return multivalue.compare(result, expected, _zig_scalar_equal)


def _zig_scalar_equal(result, expected) -> bool:
    if result == expected:
        return True
    if result is None or expected is None:
        return False
    try:
        return math.isclose(float(result), float(expected), rel_tol=0.0, abs_tol=1e-12)
    except (TypeError, ValueError):
        return False


def load_zig(source_file: str, function_name: str, arg_count: int):
    """Compile once and return a callable. Does not download a compiler."""
    if not source_file:
        raise FileNotFoundError(f"Zig source not found: {source_file}")
    resolved = _resolve_path(source_file)
    try:
        ident = _file_ident(resolved)
    except OSError:
        raise FileNotFoundError(f"Zig source not found: {source_file}")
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
    ret_kind, arg_kinds = parse_zig_signature(text, function_name, arg_count)
    zig = find_zig()
    if not zig:
        raise RuntimeError("Zig backend requested, no zig on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    os.makedirs(build_dir, exist_ok=True)
    cache_dir = os.path.join(build_dir, "zig-cache")
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function_name) or "fn"
    dll_path = os.path.join(build_dir, f"xylem_zig_{safe}_{digest}.dll")
    command = [zig, "build-lib", "-dynamic", "-O", _ZIG_OPT, "--cache-dir", cache_dir,
               f"-femit-bin={dll_path}", source_file]
    built = subprocess.run(command, capture_output=True, text=True)
    if built.returncode != 0:
        # Windows may lock a prior DLL; fall back to a unique output path.
        dll_path = os.path.join(build_dir, f"xylem_zig_{safe}_{digest}_{os.getpid()}.dll")
        command = [zig, "build-lib", "-dynamic", "-O", _ZIG_OPT, "--cache-dir", cache_dir,
                   f"-femit-bin={dll_path}", source_file]
        built = subprocess.run(command, capture_output=True, text=True)
        if built.returncode != 0:
            raise RuntimeError((built.stderr or built.stdout or "Zig compile failed").strip())
    import ctypes
    lib = ctypes.CDLL(dll_path)
    raw_fn = getattr(lib, function_name)
    raw_fn.restype = _ctype(ret_kind)
    raw_fn.argtypes = [_ctype(kind) for kind in arg_kinds]

    def wrapper(*args, _fn=raw_fn, _kinds=arg_kinds, _ret=ret_kind):
        encoded = [_encode_arg(item, kind) for item, kind in zip(args, _kinds)]
        return _decode_result(_fn(*encoded), _ret)

    _loaded[live_key] = {
        "ident": ident,
        "digest": digest,
        "wrapper": wrapper,
        "raw_fn": raw_fn,
        "ret_kind": ret_kind,
        "arg_kinds": arg_kinds,
    }
    _call_cache[(source_file, function_name, arg_count)] = (resolved, ident, wrapper)
    return wrapper


def call_zig(source_file: str, function_name: str, args: list):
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
    fn = load_zig(source_file, function_name, arg_count)
    return fn(*args)


_bench_libs = {}


def _zig_bench_source(text: str, function_name: str, arg_kinds: list) -> str:
    """The unchanged source plus a native timing loop export (native_bench.py ABI).

    The clock is called directly (QueryPerformanceCounter on Windows,
    clock_gettime elsewhere) so the stub does not depend on std.time, whose
    clock API moved between Zig releases. Zig rejects unused locals and
    parameters, so only the arrays the call reads are named.
    """
    arity = len(arg_kinds)
    call_args = []
    for k, kind in enumerate(arg_kinds):
        if kind == "double":
            call_args.append(f"xy_d[xy_at + {k}]")
        elif kind == "float":
            call_args.append(f"@floatCast(xy_d[xy_at + {k}])")
        elif kind == "bool":
            call_args.append(f"xy_i[xy_at + {k}] != 0")
        else:
            call_args.append(f"@intCast(xy_i[xy_at + {k}])")
    uses_d = any(kind in ("double", "float") for kind in arg_kinds)
    uses_i = any(kind not in ("double", "float") for kind in arg_kinds)
    discards = []
    if not uses_d:
        discards.append("    _ = xy_d;")
    if not uses_i:
        discards.append("    _ = xy_i;")
    at_line = f"            const xy_at = xy_c * {arity};\n" if arity else ""
    return text.rstrip("\n") + f"""

// ---- Generated by xylem zig_caller (native_bench). Bench-only build; not hashed. ----
const xylem_bench_builtin = @import("builtin");
const XylemBenchKernel32 = struct {{
    extern "kernel32" fn QueryPerformanceCounter(count: *i64) callconv(.winapi) c_int;
    extern "kernel32" fn QueryPerformanceFrequency(freq: *i64) callconv(.winapi) c_int;
}};
const XylemBenchTimespec = extern struct {{ sec: isize, nsec: isize }};
const XylemBenchLibc = struct {{
    extern "c" fn clock_gettime(clock: c_int, ts: *XylemBenchTimespec) c_int;
}};
fn xylem_bench_now_ns() i64 {{
    if (comptime xylem_bench_builtin.os.tag == .windows) {{
        var count: i64 = 0;
        var freq: i64 = 1;
        _ = XylemBenchKernel32.QueryPerformanceCounter(&count);
        _ = XylemBenchKernel32.QueryPerformanceFrequency(&freq);
        return @divTrunc(count, freq) * 1_000_000_000 + @divTrunc(@mod(count, freq) * 1_000_000_000, freq);
    }} else {{
        var ts: XylemBenchTimespec = undefined;
        const monotonic: c_int = if (comptime xylem_bench_builtin.os.tag == .macos) 6 else 1;
        _ = XylemBenchLibc.clock_gettime(monotonic, &ts);
        return @as(i64, ts.sec) * 1_000_000_000 + @as(i64, ts.nsec);
    }}
}}
export fn xylem_bench(xy_d: [*]const f64, xy_i: [*]const i64, xy_n: c_int, xy_loops: c_int, xy_sink: *f64) i64 {{
{chr(10).join(discards + ["    _ = xy_sink;"])}
    const n: usize = @intCast(xy_n);
    const loops: usize = @intCast(xy_loops);
    const xy_t0 = xylem_bench_now_ns();
    var xy_l: usize = 0;
    while (xy_l < loops) : (xy_l += 1) {{
        var xy_c: usize = 0;
        while (xy_c < n) : (xy_c += 1) {{
{at_line}            const xy_r = {function_name}({", ".join(call_args)});
            // Keep every result; the pointer form adds a memory clobber, so no hoisting.
            @import("std").mem.doNotOptimizeAway(&xy_r);
        }}
    }}
    return xylem_bench_now_ns() - xy_t0;
}}
"""


def _zig_bench_fn(resolved: str, function_name: str, arg_kinds: list):
    from . import native_bench
    text, digest = _cached_source(resolved)
    key = (resolved, function_name, len(arg_kinds), digest)
    hit = _bench_libs.get(key)
    if hit is not None:
        return hit
    zig = find_zig()
    if not zig:
        raise RuntimeError("Zig backend requested, no zig on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    os.makedirs(build_dir, exist_ok=True)
    cache_dir = os.path.join(build_dir, "zig-cache")
    safe = native_bench.safe_name(function_name)
    bench_src = os.path.join(build_dir, f"xylem_zigbench_{safe}_{digest}.zig")
    with open(bench_src, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(_zig_bench_source(text, function_name, arg_kinds))
    libc = [] if os.name == "nt" else ["-lc"]
    built = None
    for suffix in ("", f"_{os.getpid()}"):
        # Windows may lock a prior DLL; fall back to a unique output path.
        dll_path = os.path.join(build_dir, f"xylem_zigbench_{safe}_{digest}{suffix}.dll")
        command = [zig, "build-lib", "-dynamic", "-O", _ZIG_OPT, "--cache-dir", cache_dir,
                   f"-femit-bin={dll_path}"] + libc + [bench_src]
        built = subprocess.run(command, capture_output=True, text=True)
        if built.returncode == 0:
            break
    else:
        raise RuntimeError((built.stderr or built.stdout or "Zig bench compile failed").strip())
    import ctypes
    bench_fn = native_bench.bind(ctypes.CDLL(dll_path))
    _bench_libs[key] = bench_fn
    return bench_fn


def time_zig(source_file: str, function_name: str, cases: list):
    """Time calls only. Compile happens once and is not included.

    Same native loop as time_c (native_bench.py), timed with
    QueryPerformanceCounter inside the bench-only DLL.
    """
    if not cases:
        return None
    from . import native_bench
    arg_count = len(cases[0].get("args") or [])
    load_zig(source_file, function_name, arg_count)
    arg_kinds = _loaded[(_resolve_path(source_file), function_name, arg_count)]["arg_kinds"]
    bench_fn = _zig_bench_fn(_resolve_path(source_file), function_name, arg_kinds)
    slots = ["f" if kind in ("double", "float") else "i" for kind in arg_kinds]
    return native_bench.measure(bench_fn, cases, slots)


def find_zig():
    global _zig_name
    if _zig_name:
        return _zig_name
    try:
        found = subprocess.run(["zig", "version"], capture_output=True, text=True)
    except FileNotFoundError:
        return ""
    if found.returncode == 0:
        _zig_name = "zig"
        return "zig"
    return ""
