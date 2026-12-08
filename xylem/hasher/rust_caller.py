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
_rustc_name = None

# rustc -O is equivalent to -C opt-level=3. Include the tag in DLL names so
# stale unoptimized builds are not reused.
_RS_OPT = "-O"
_RS_OPT_TAG = "O"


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
        raise FileNotFoundError(f"Rust source not found: {path}")
    return (st.st_mtime_ns, st.st_size)


def _source_digest_from_text(text: str) -> str:
    hasher = hashlib.sha256()
    hasher.update(text.encode("utf-8"))
    hasher.update(b"\0opt=")
    hasher.update(_RS_OPT_TAG.encode("ascii"))
    return hasher.hexdigest()[:16]


def _cached_source(resolved: str, ident=None):
    """Return (text, digest) cached by (path, mtime_ns, size)."""
    if ident is None:
        try:
            ident = _file_ident(resolved)
        except OSError:
            return "", ""
    hit = _source_meta.get(resolved)
    if hit is not None and hit[0] == ident:
        return hit[1], hit[2]
    try:
        with open(resolved, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError:
        return "", ""
    digest = _source_digest_from_text(text)
    _source_meta[resolved] = (ident, text, digest)
    return text, digest


def _source_text(source_file: str) -> str:
    try:
        resolved = _resolve_path(source_file)
        text, _digest = _cached_source(resolved)
        return text
    except OSError:
        return ""


_FLOAT_TYPES = ("f64", "f32")
_SIGNATURE = re.compile(r"\bfn\s+([A-Za-z_]\w*)\s*\(([^)]*)\)\s*(?:->\s*([A-Za-z_][\w:]*))?")


def _declared_signature(text: str, function_name: str = ""):
    """(param_types, return_type) from `fn name(a: T, ...) -> R`, or None.

    The declared signature is the ABI boundary; types used inside the body
    are not. Last matching declaration wins. No `->` means return type "()".
    """
    found = None
    for match in _SIGNATURE.finditer(text):
        if not function_name or match.group(1) == function_name:
            found = match
    if found is None:
        return None
    params = []
    for part in found.group(2).split(","):
        if ":" in part:
            params.append(part.split(":", 1)[1].strip())
    return params, (found.group(3) or "()")


def _uses_float_in_text(text: str, function_name: str = "") -> bool:
    signature = _declared_signature(text, function_name)
    if signature is not None:
        return any(param in _FLOAT_TYPES for param in signature[0])
    return "f64" in text or "f32" in text


def _uses_float_args(source_file: str, function_name: str = "") -> bool:
    text = _source_text(source_file)
    return _uses_float_in_text(text, function_name)


def _abi_kind_from_text(text: str, function_name: str = "") -> str:
    for line in text.splitlines():
        if line.strip() == "// xylem:returns optional_bool":
            return "optional_bool"
    signature = _declared_signature(text, function_name)
    if signature is not None:
        returns = signature[1]
        if returns == "bool":
            return "bool"
        if returns in _FLOAT_TYPES:
            return "float"
        return "int"
    # No parsable signature: the old whole-text guess.
    if "-> bool" in text:
        return "bool"
    if "f64" in text or "f32" in text:
        return "float"
    return "int"


def _struct_return(text: str, function_name: str = ""):
    """(struct name, field names) when the declared return type is a struct
    defined in the same file as `#[repr(C)] pub struct Name { pub x: f64, ... }`.

    Multi-value results, the same convention C++ uses: return a plain struct
    of f64 fields by value. Its fields, in declaration order, come back as a
    Python list, compared item by item. Any other return type gives None and
    keeps the scalar ABI exactly as before.
    """
    signature = _declared_signature(text, function_name)
    if signature is None:
        return None
    returns = signature[1]
    if returns in _FLOAT_TYPES or returns in ("bool", "()") or returns in _RS_INT_TYPES:
        return None
    match = re.search(r"#\[repr\(C\)\]\s*(?:pub\s+)?struct\s+" + re.escape(returns) + r"\s*\{([^{}]*)\}", text)
    if match is None:
        return None
    fields = []
    for part in match.group(1).split(","):
        part = part.strip()
        if not part:
            continue
        name, _, rust_type = part.partition(":")
        name = name.strip()
        if name.startswith("pub "):
            name = name[len("pub "):].strip()
        if rust_type.strip() != "f64" or not re.fullmatch(r"[A-Za-z_]\w*", name):
            raise RuntimeError(f"Rust struct {returns}: only f64 fields are supported, got {part!r}")
        fields.append(name)
    if not fields:
        raise RuntimeError(f"Rust struct {returns} has no fields")
    if any(param != "f64" for param in signature[0]):
        raise RuntimeError(f"Rust struct return {returns}: only f64 parameters are supported, got {signature[0]}")
    return returns, fields


def _abi_kind(source_file: str, function_name: str = "") -> str:
    """Detect ABI from the Rust function's declared return type.

    - optional_bool: marker `// xylem:returns optional_bool` (i32: 1 true, 0 false, -1 None)
    - bool: signature returns bool (comparisons)
    - float: signature returns f64/f32 (optional NaN stands for None)
    - int: anything else (i32 path), even when the body uses f64 internally
    Falls back to scanning the whole text only when no signature parses.
    """
    return _abi_kind_from_text(_source_text(source_file), function_name)


def _encode_arg(item, kind: str):
    if item is None:
        if kind in ("float", "bool", "optional_bool"):
            return float("nan")
        raise TypeError("None arg is only supported on float/bool Rust backends")
    if kind == "int":
        return int(item)
    if kind in ("bool", "optional_bool"):
        # Match float-arg bool backends; int-arg bool backends get ints via load.
        return float(item) if not isinstance(item, bool) else float(int(item))
    # float
    return float(item)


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
    if kind == "float":
        result = float(raw)
        if math.isnan(result):
            return None
        if result.is_integer() and abs(result) < 2**53:
            return int(result)
        return result
    return int(raw)


def load_rust(source_file: str, function_name: str, arg_count: int):
    """Compile once and return a callable. Does not download a compiler."""
    if not source_file:
        raise FileNotFoundError(f"Rust source not found: {source_file}")
    resolved = _resolve_path(source_file)
    try:
        ident = _file_ident(resolved)
    except OSError:
        raise FileNotFoundError(f"Rust source not found: {source_file}")
    live_key = (resolved, function_name, arg_count, _RS_OPT_TAG)
    entry = _loaded.get(live_key)
    if entry is not None and entry["ident"] == ident:
        _call_cache[(source_file, function_name, arg_count)] = (resolved, ident, entry["wrapper"])
        return entry["fn"], entry["kind"]
    text, digest = _cached_source(resolved, ident)
    kind = _abi_kind_from_text(text, function_name)
    struct_ret = _struct_return(text, function_name)
    if struct_ret is not None:
        kind = "struct"
    uses_float = _uses_float_in_text(text, function_name)
    if entry is not None and entry.get("digest") == digest:
        entry["ident"] = ident
        _call_cache[(source_file, function_name, arg_count)] = (resolved, ident, entry["wrapper"])
        return entry["fn"], entry["kind"]
    rustc = find_rustc()
    if not rustc:
        raise RuntimeError("Rust backend requested, no rustc on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    os.makedirs(build_dir, exist_ok=True)
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function_name) or "fn"
    dll_path = os.path.join(build_dir, f"xylem_rs_{safe}_{_RS_OPT_TAG}.dll")
    command = [rustc, "--crate-type", "cdylib", _RS_OPT, "-o", dll_path, source_file]
    built = subprocess.run(command, capture_output=True, text=True)
    if built.returncode != 0:
        # Windows may lock a prior DLL; fall back to a unique output path.
        dll_path = os.path.join(build_dir, f"xylem_rs_{safe}_{_RS_OPT_TAG}_{os.getpid()}.dll")
        command = [rustc, "--crate-type", "cdylib", _RS_OPT, "-o", dll_path, source_file]
        built = subprocess.run(command, capture_output=True, text=True)
        if built.returncode != 0:
            raise RuntimeError((built.stderr or built.stdout or "Rust compile failed").strip())
    import ctypes
    lib = ctypes.CDLL(dll_path)
    fn = getattr(lib, function_name)
    if kind == "struct":
        fn.restype = type("XylemRustResult", (ctypes.Structure,),
                          {"_fields_": [(field, ctypes.c_double) for field in struct_ret[1]]})
        fn.argtypes = [ctypes.c_double] * arg_count
    elif kind == "optional_bool":
        fn.restype = ctypes.c_int
        if uses_float:
            fn.argtypes = [ctypes.c_double] * arg_count
        else:
            fn.argtypes = [ctypes.c_int] * arg_count
    elif kind == "bool":
        fn.restype = ctypes.c_bool
        # Bool jobs with f64 params use doubles; plain i32 bool jobs stay ints.
        if uses_float:
            fn.argtypes = [ctypes.c_double] * arg_count
        else:
            fn.argtypes = [ctypes.c_int] * arg_count
    elif kind == "float":
        fn.restype = ctypes.c_double
        fn.argtypes = [ctypes.c_double] * arg_count
    else:
        fn.restype = ctypes.c_int
        fn.argtypes = [ctypes.c_int] * arg_count
    int_bool_args = kind in ("bool", "optional_bool") and not uses_float

    if kind == "struct":
        def wrapper(*args, _fn=fn, _fields=tuple(struct_ret[1])):
            raw = _fn(*[_encode_arg(item, "float") for item in args])
            return [_decode_result(getattr(raw, field), "float") for field in _fields]
    elif int_bool_args:
        if kind == "bool":
            def wrapper(*args, _fn=fn):
                encoded = [int(item) for item in args]
                return bool(_fn(*encoded))
        else:
            def wrapper(*args, _fn=fn, _kind=kind):
                encoded = [int(item) for item in args]
                return _decode_result(_fn(*encoded), _kind)
    else:
        def wrapper(*args, _fn=fn, _kind=kind):
            encoded = [_encode_arg(item, _kind) for item in args]
            return _decode_result(_fn(*encoded), _kind)

    _loaded[live_key] = {
        "ident": ident,
        "digest": digest,
        "fn": fn,
        "kind": kind,
        "wrapper": wrapper,
        "uses_float": uses_float,
        "int_bool_args": int_bool_args,
    }
    _call_cache[(source_file, function_name, arg_count)] = (resolved, ident, wrapper)
    return fn, kind


def call_rust(source_file: str, function_name: str, args: list):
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
    load_rust(source_file, function_name, arg_count)
    _resolved, _ident, wrapper = _call_cache[(source_file, function_name, arg_count)]
    return wrapper(*args)


_RS_INT_TYPES = ("i8", "i16", "i32", "i64", "i128", "isize", "u8", "u16", "u32", "u64", "u128", "usize")
_bench_libs = {}


def _rust_bench_source(text: str, function_name: str, param_types: list) -> str:
    """The unchanged source plus a native timing loop export (native_bench.py ABI)."""
    arity = len(param_types)
    call_args = []
    for k, rust_type in enumerate(param_types):
        if rust_type in _FLOAT_TYPES:
            call_args.append(f"(*xy_d.add(xy_at + {k})) as {rust_type}")
        elif rust_type in _RS_INT_TYPES:
            call_args.append(f"(*xy_i.add(xy_at + {k})) as {rust_type}")
        elif rust_type == "bool":
            call_args.append(f"(*xy_i.add(xy_at + {k})) != 0")
        else:
            raise RuntimeError(f"Rust bench: unsupported parameter type {rust_type}")
    return text.rstrip("\n") + f"""

// ---- Generated by xylem rust_caller (native_bench). Bench-only build; not hashed. ----
#[no_mangle]
#[allow(unused_unsafe, unused_variables)]
pub extern "C" fn xylem_bench(xy_d: *const f64, xy_i: *const i64, xy_n: i32, xy_loops: i32, xy_sink: *mut f64) -> i64 {{
    let xy_t0 = ::std::time::Instant::now();
    for _ in 0..xy_loops {{
        for xy_c in 0..(xy_n as usize) {{
            let xy_at = xy_c * {arity};
            let xy_r = unsafe {{ {function_name}({", ".join(call_args)}) }};
            // Keep every result; black_box also acts as a memory barrier, so no hoisting.
            ::std::hint::black_box(xy_r);
        }}
    }}
    xy_t0.elapsed().as_nanos() as i64
}}
"""


def _rust_bench_fn(resolved: str, function_name: str):
    from . import native_bench
    text, digest = _cached_source(resolved)
    signature = _declared_signature(text, function_name)
    if signature is None:
        raise RuntimeError(f"Rust bench: no parsable signature for {function_name}")
    param_types = signature[0]
    key = (resolved, function_name, len(param_types), digest)
    hit = _bench_libs.get(key)
    if hit is not None:
        return hit
    rustc = find_rustc()
    if not rustc:
        raise RuntimeError("Rust backend requested, no rustc on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    os.makedirs(build_dir, exist_ok=True)
    safe = native_bench.safe_name(function_name)
    bench_src = os.path.join(build_dir, f"xylem_rsbench_{safe}_{digest}.rs")
    with open(bench_src, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(_rust_bench_source(text, function_name, param_types))
    built = None
    for suffix in ("", f"_{os.getpid()}"):
        # Windows may lock a prior DLL; fall back to a unique output path.
        dll_path = os.path.join(build_dir, f"xylem_rsbench_{safe}_{digest}{suffix}.dll")
        command = [rustc, "--crate-type", "cdylib", _RS_OPT, "-o", dll_path, bench_src]
        built = subprocess.run(command, capture_output=True, text=True)
        if built.returncode == 0:
            break
    else:
        raise RuntimeError((built.stderr or built.stdout or "Rust bench compile failed").strip())
    import ctypes
    slots = ["f" if rust_type in _FLOAT_TYPES else "i" for rust_type in param_types]
    hit = (native_bench.bind(ctypes.CDLL(dll_path)), slots)
    _bench_libs[key] = hit
    return hit


def time_rust(source_file: str, function_name: str, cases: list):
    """Time calls only. Compile happens once and is not included.

    The loop runs inside native code (native_bench.py): a bench-only DLL
    times the whole case battery with std::time::Instant, keeps every result
    with black_box, and grows the loop count until one batch lasts >= 50 ms.
    Microseconds per call, 6 decimals.
    """
    if not cases:
        return None
    from . import native_bench
    arg_count = len(cases[0].get("args") or [])
    load_rust(source_file, function_name, arg_count)
    bench_fn, slots = _rust_bench_fn(_resolve_path(source_file), function_name)
    return native_bench.measure(bench_fn, cases, slots)


def find_rustc():
    global _rustc_name
    if _rustc_name:
        return _rustc_name
    try:
        found = subprocess.run(["rustc", "--version"], capture_output=True, text=True)
    except FileNotFoundError:
        return ""
    if found.returncode == 0:
        _rustc_name = "rustc"
        return "rustc"
    return ""
