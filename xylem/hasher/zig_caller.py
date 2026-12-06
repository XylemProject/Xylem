import hashlib
import math
import os
import re
import stat
import subprocess
import time

# Zig builds a C-ABI shared library with no runtime and no C compiler, so it
# loads through ctypes like C and Rust. The function must be `export fn`.
# Argument and return types come from the declaration. Supported types:
# i32/c_int, i64/c_longlong/isize, f32/c_float, f64/c_double, bool.
# `// xylem:returns optional_bool` on an integer return selects the tri-state
# (1 true, 0 false, -1 None), as in C and Rust.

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
    for zig_type in arg_types + [ret_type]:
        if zig_type not in _ZIG_TYPES:
            raise RuntimeError(f"Unsupported Zig signature type: {zig_type}")
    if len(arg_types) != arg_count:
        raise RuntimeError(
            f"Zig fn has {len(arg_types)} parameters, but {arg_count} were provided"
        )
    ret_kind = _ZIG_TYPES[ret_type]
    for line in text.splitlines():
        if line.strip() == "// xylem:returns optional_bool":
            if ret_kind not in ("int", "int64", "isize"):
                raise RuntimeError("optional_bool needs an integer return in Zig")
            ret_kind = "optional_bool"
            break
    return ret_kind, [_ZIG_TYPES[zig_type] for zig_type in arg_types]


def _ctype(kind: str):
    import ctypes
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


def _decode_result(raw, kind: str):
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
    """Exact match for ints, bools, and None; allow tiny float noise."""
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


def time_zig(source_file: str, function_name: str, cases: list):
    """Time calls only. Compile happens once and is not included.

    Matches time_c: encode arguments once, then time the raw ctypes function.
    """
    if not cases:
        return None
    arg_count = len(cases[0].get("args") or [])
    load_zig(source_file, function_name, arg_count)
    entry = _loaded[(_resolve_path(source_file), function_name, arg_count)]
    raw_fn = entry["raw_fn"]
    arg_kinds = entry["arg_kinds"]
    prepared = []
    for case in cases:
        args = case.get("args") or []
        prepared.append([_encode_arg(item, kind) for item, kind in zip(args, arg_kinds)])
    for args in prepared:
        raw_fn(*args)
    loops = 300
    start = time.perf_counter()
    for _ in range(loops):
        for args in prepared:
            raw_fn(*args)
    elapsed = time.perf_counter() - start
    return round((elapsed / (loops * max(len(prepared), 1))) * 1_000_000, 3)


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
