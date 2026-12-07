import hashlib
import math
import os
import re
import stat
import subprocess
import time

_loaded = {}
_source_meta = {}
_resolve_cache = {}
_call_cache = {}
_gcc_name = None

_SIGNATURE_RE = re.compile(
    r"^//\s*xylem:signature\s+([A-Za-z_][A-Za-z0-9_]*)\s*\((.*)\)\s*$"
)

_C_OPT = "-O2"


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
        raise FileNotFoundError(f"C source not found: {path}")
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
    hasher.update(_C_OPT.encode("ascii"))
    digest = hasher.hexdigest()[:8]
    text = data.decode("utf-8")
    _source_meta[resolved] = (ident, text, digest)
    return text, digest


def _source_digest(source_file: str) -> str:
    """Hash source plus the opt flag so stale unoptimized DLLs are not reused."""
    resolved = _resolve_path(source_file)
    _text, digest = _cached_source(resolved)
    return digest


def _source_text(source_file: str) -> str:
    resolved = _resolve_path(source_file)
    text, _digest = _cached_source(resolved)
    return text


def _normalize_c_type(name: str) -> str:
    name = (name or "").strip().lower()
    if name == "int":
        return "int"
    if name in ("double", "float"):
        return "double"
    raise RuntimeError(f"Unsupported C signature type: {name}")


def _optional_bool_in_text(text: str) -> bool:
    for line in text.splitlines():
        if line.strip() == "// xylem:returns optional_bool":
            return True
    return False


def _has_optional_bool(source_file: str) -> bool:
    return _optional_bool_in_text(_source_text(source_file))


def parse_c_signature(source_file: str, arg_count: int):
    """Return (return_kind, arg_kinds). No marker means all ints.

    `// xylem:returns optional_bool` overrides the return kind (int: 1/0/-1).
    Argument types still come from `// xylem:signature` when present.
    """
    text = _source_text(source_file)
    parsed = None
    for line in text.splitlines():
        match = _SIGNATURE_RE.match(line.strip())
        if match:
            parsed = match
            break
    if parsed is None:
        ret_kind, arg_kinds = "int", ["int"] * arg_count
    else:
        ret_kind = _normalize_c_type(parsed.group(1))
        raw_args = parsed.group(2).strip()
        if not raw_args:
            arg_kinds = []
        else:
            arg_kinds = [_normalize_c_type(part) for part in raw_args.split(",")]
        if len(arg_kinds) != arg_count:
            raise RuntimeError(
                f"C signature has {len(arg_kinds)} argument types, but {arg_count} were provided"
            )
    if _optional_bool_in_text(text):
        ret_kind = "optional_bool"
    return ret_kind, arg_kinds


def _ctype(kind: str):
    import ctypes
    if kind == "double":
        return ctypes.c_double
    # int and optional_bool both use c_int
    return ctypes.c_int


def _encode_arg(item, kind: str):
    if item is None:
        if kind == "double":
            return float("nan")
        raise TypeError("None arg is only supported on double C backends")
    if kind == "double":
        return float(item)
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
    if kind == "double":
        result = float(raw)
        if math.isnan(result):
            return None
        if result.is_integer() and abs(result) < 2**53:
            return int(result)
        return result
    return int(raw)


def _arg_encoder(kind: str):
    if kind == "double":
        def encode(item):
            if item is None:
                return float("nan")
            return float(item)
        return encode

    def encode(item):
        if item is None:
            raise TypeError("None arg is only supported on double C backends")
        return int(item)
    return encode


def _result_decoder(kind: str):
    if kind == "optional_bool":
        def decode(raw):
            value = int(raw)
            if value == 1:
                return True
            if value == 0:
                return False
            if value == -1:
                return None
            raise RuntimeError(f"optional_bool expected 1, 0, or -1, got {value}")
        return decode
    if kind == "double":
        def decode(raw):
            result = float(raw)
            if math.isnan(result):
                return None
            if result.is_integer() and abs(result) < 2**53:
                return int(result)
            return result
        return decode

    def decode(raw):
        return int(raw)
    return decode


def c_values_equal(result, expected) -> bool:
    """Exact match for ints and None; allow tiny float noise."""
    if result == expected:
        return True
    if result is None or expected is None:
        return False
    try:
        return math.isclose(float(result), float(expected), rel_tol=0.0, abs_tol=1e-12)
    except (TypeError, ValueError):
        return False


def load_c(source_file: str, function_name: str, arg_count: int):
    """Compile once and return a callable. Does not download a compiler."""
    if not source_file:
        raise FileNotFoundError(f"C source not found: {source_file}")
    resolved = _resolve_path(source_file)
    try:
        ident = _file_ident(resolved)
    except OSError:
        raise FileNotFoundError(f"C source not found: {source_file}")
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
    ret_kind, arg_kinds = parse_c_signature(resolved, arg_count)
    gcc = find_gcc()
    if not gcc:
        raise RuntimeError("C backend requested, no gcc or clang on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    os.makedirs(build_dir, exist_ok=True)
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function_name) or "fn"
    dll_path = os.path.join(build_dir, f"xylem_c_{safe}_{digest}.dll")
    command = [gcc, _C_OPT, "-shared", "-o", dll_path, source_file, "-Wl,--export-dynamic"]
    built = subprocess.run(command, capture_output=True, text=True)
    if built.returncode != 0:
        # Windows may lock a prior DLL; fall back to a unique output path.
        dll_path = os.path.join(build_dir, f"xylem_c_{safe}_{digest}_{os.getpid()}.dll")
        command = [gcc, _C_OPT, "-shared", "-o", dll_path, source_file, "-Wl,--export-dynamic"]
        built = subprocess.run(command, capture_output=True, text=True)
        if built.returncode != 0:
            raise RuntimeError(built.stderr.strip() or "C compile failed")
    import ctypes
    lib = ctypes.CDLL(dll_path)
    raw_fn = getattr(lib, function_name)
    raw_fn.restype = _ctype(ret_kind)
    raw_fn.argtypes = [_ctype(kind) for kind in arg_kinds]
    encoders = [_arg_encoder(kind) for kind in arg_kinds]
    decoder = _result_decoder(ret_kind)

    def wrapper(*args, _fn=raw_fn, _encoders=encoders, _decoder=decoder):
        encoded = [encode(item) for encode, item in zip(_encoders, args)]
        return _decoder(_fn(*encoded))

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


def c_raw_parts(source_file: str, function_name: str, arg_count: int):
    """Return (wrapper, raw_fn, ret_kind, arg_kinds) after a load."""
    load_c(source_file, function_name, arg_count)
    resolved = _resolve_path(source_file)
    entry = _loaded[(resolved, function_name, arg_count)]
    return entry["wrapper"], entry["raw_fn"], entry["ret_kind"], entry["arg_kinds"]


def call_c(source_file: str, function_name: str, args: list):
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
    fn = load_c(source_file, function_name, arg_count)
    return fn(*args)


_bench_libs = {}


def _c_bench_fn(resolved: str, function_name: str, ret_kind: str, arg_kinds: list):
    """Build (once per source digest) the bench-only DLL: the source plus a
    native timing loop (see native_bench.py). The load()/hash-dir DLL is not
    touched."""
    from . import native_bench
    _text, digest = _cached_source(resolved)
    key = (resolved, function_name, len(arg_kinds), digest)
    hit = _bench_libs.get(key)
    if hit is not None:
        return hit
    gcc = find_gcc()
    if not gcc:
        raise RuntimeError("C backend requested, no gcc or clang on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    os.makedirs(build_dir, exist_ok=True)
    safe = native_bench.safe_name(function_name)
    ret_type = "double" if ret_kind == "double" else "int"
    bench_src = os.path.join(build_dir, f"xylem_cbench_{safe}_{digest}.c")
    with open(bench_src, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(native_bench.c_family_source(resolved, function_name, ret_type, arg_kinds))
    built = None
    for suffix in ("", f"_{os.getpid()}"):
        # Windows may lock a prior DLL; fall back to a unique output path.
        dll_path = os.path.join(build_dir, f"xylem_cbench_{safe}_{digest}{suffix}.dll")
        command = [gcc, _C_OPT, "-shared", "-o", dll_path, bench_src, "-Wl,--export-dynamic"]
        built = subprocess.run(command, capture_output=True, text=True)
        if built.returncode == 0:
            break
    else:
        raise RuntimeError(built.stderr.strip() or "C bench compile failed")
    import ctypes
    bench_fn = native_bench.bind(ctypes.CDLL(dll_path))
    _bench_libs[key] = bench_fn
    return bench_fn


def time_c(source_file: str, function_name: str, cases: list):
    """Time calls only. Compile happens once and is not included.

    The loop runs inside native code (native_bench.py): a bench-only DLL
    times the whole case battery on QueryPerformanceCounter, keeps every
    result, and grows the loop count until one batch lasts >= 50 ms.
    Microseconds per call, 6 decimals.
    """
    if not cases:
        return None
    from . import native_bench
    arg_count = len(cases[0].get("args") or [])
    _wrapper, _raw_fn, ret_kind, arg_kinds = c_raw_parts(source_file, function_name, arg_count)
    bench_fn = _c_bench_fn(_resolve_path(source_file), function_name, ret_kind, arg_kinds)
    slots = ["f" if kind == "double" else "i" for kind in arg_kinds]
    return native_bench.measure(bench_fn, cases, slots)


def find_gcc():
    global _gcc_name
    if _gcc_name:
        return _gcc_name
    for name in ("gcc", "clang"):
        try:
            found = subprocess.run([name, "--version"], capture_output=True, text=True)
        except FileNotFoundError:
            continue
        if found.returncode == 0:
            _gcc_name = name
            return name
    return ""
