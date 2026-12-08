import hashlib
import os
import stat
import subprocess
import time

# C++ builds a shared library with g++ (or clang++) and loads it through ctypes,
# like C. The function must be declared `extern "C"` so its symbol is not
# name-mangled. Types follow the C caller exactly: no marker means int args and
# an int return; `// xylem:signature double(double, double)` selects double;
# `// xylem:returns optional_bool` selects the int tri-state (1 true, 0 false,
# -1 None). Those markers, and the encode/decode helpers, are shared with
# c_caller.py so C and C++ cannot drift on numeric semantics. Build flags,
# caches, and the toolchain are C++'s own.
#
# Multi-value results: return a plain struct of int/double fields by value,
# declared in the same file, and name the struct as the signature's return
# type:
#     // xylem:signature Vec2(double, double)
#     struct Vec2 { double x; double y; };
#     extern "C" Vec2 swap(double a, double b) { return Vec2{b, a}; }
# The struct maps to a ctypes.Structure restype; its fields, in declaration
# order, come back as a Python list, compared item by item. C is unchanged.
import re

from . import multivalue
from .c_caller import (
    _SIGNATURE_RE,
    _arg_encoder,
    _ctype,
    _encode_arg,
    _normalize_c_type,
    _optional_bool_in_text,
    _result_decoder,
    c_values_equal,
)

_loaded = {}
_source_meta = {}
_resolve_cache = {}
_call_cache = {}
_gpp_name = None

_CPP_OPT = "-O2"
_CPP_STD = "c++17"


def _link_flags():
    """Same portable export flag as c_caller.py.

    On Windows (MinGW) libstdc++ and libgcc are linked statically: Python 3.8+
    does not search PATH for a DLL's dependencies, so a g++ DLL that needs
    libstdc++-6.dll would fail to load from ctypes. Elsewhere, -fPIC keeps the
    shared object position independent.
    """
    if os.name == "nt":
        return ["-static-libstdc++", "-static-libgcc", "-Wl,--export-dynamic"]
    return ["-fPIC", "-Wl,--export-dynamic"]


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
        raise FileNotFoundError(f"C++ source not found: {path}")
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
    hasher.update(_CPP_OPT.encode("ascii"))
    hasher.update(b"\0std=")
    hasher.update(_CPP_STD.encode("ascii"))
    digest = hasher.hexdigest()[:8]
    text = data.decode("utf-8")
    _source_meta[resolved] = (ident, text, digest)
    return text, digest


_STRUCT_FIELD_TYPES = {"int": "int", "double": "double", "float": "double"}


def _struct_fields(text: str, name: str):
    """(field names, field kinds) of `struct Name { double x; double y; };`."""
    match = re.search(r"\bstruct\s+" + re.escape(name) + r"\s*\{([^{}]*)\}", text)
    if match is None:
        raise RuntimeError(f"Unsupported C++ signature type: {name} (no struct {name} {{...}} in the source)")
    names, kinds = [], []
    for decl in match.group(1).split(";"):
        decl = decl.strip()
        if not decl:
            continue
        words = decl.split(None, 1)
        if len(words) != 2 or words[0] not in _STRUCT_FIELD_TYPES:
            raise RuntimeError(f"Unsupported C++ struct field in {name}: {decl}")
        for field in words[1].split(","):
            field = field.strip()
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", field):
                raise RuntimeError(f"Unsupported C++ struct field in {name}: {decl}")
            names.append(field)
            kinds.append(_STRUCT_FIELD_TYPES[words[0]])
    if not kinds:
        raise RuntimeError(f"C++ struct {name} has no fields")
    return names, kinds


def _ret_ctype(ret_kind):
    if isinstance(ret_kind, tuple):
        import ctypes
        _name, fields, kinds = ret_kind
        return type("XylemCppResult", (ctypes.Structure,),
                    {"_fields_": [(f, _ctype(k)) for f, k in zip(fields, kinds)]})
    return _ctype(ret_kind)


def _ret_decoder(ret_kind):
    if isinstance(ret_kind, tuple):
        _name, fields, kinds = ret_kind
        decoders = [(f, _result_decoder(k)) for f, k in zip(fields, kinds)]
        return lambda raw: [decode(getattr(raw, f)) for f, decode in decoders]
    return _result_decoder(ret_kind)


def parse_cpp_signature(text: str, arg_count: int):
    """Return (return_kind, arg_kinds), using the same markers as C.

    A struct return gives return_kind = (struct name, field names, field kinds).
    """
    parsed = None
    for line in text.splitlines():
        match = _SIGNATURE_RE.match(line.strip())
        if match:
            parsed = match
            break
    if parsed is None:
        ret_kind, arg_kinds = "int", ["int"] * arg_count
    else:
        ret_name = parsed.group(1)
        if ret_name.strip().lower() in ("int", "double", "float"):
            ret_kind = _normalize_c_type(ret_name)
        else:
            fields, kinds = _struct_fields(text, ret_name)
            ret_kind = (ret_name, fields, kinds)
        raw_args = parsed.group(2).strip()
        if not raw_args:
            arg_kinds = []
        else:
            arg_kinds = [_normalize_c_type(part) for part in raw_args.split(",")]
        if len(arg_kinds) != arg_count:
            raise RuntimeError(
                f"C++ signature has {len(arg_kinds)} argument types, but {arg_count} were provided"
            )
    if _optional_bool_in_text(text):
        if isinstance(ret_kind, tuple):
            raise RuntimeError("optional_bool is not supported on a C++ struct return")
        ret_kind = "optional_bool"
    return ret_kind, arg_kinds


def cpp_values_equal(result, expected) -> bool:
    """Same as C for primitives: exact for ints and None, tiny float noise allowed.
    A struct result (a list here) is compared item by item."""
    return multivalue.compare(result, expected, c_values_equal)


def load_cpp(source_file: str, function_name: str, arg_count: int):
    """Compile once and return a callable. Does not download a compiler."""
    if not source_file:
        raise FileNotFoundError(f"C++ source not found: {source_file}")
    resolved = _resolve_path(source_file)
    try:
        ident = _file_ident(resolved)
    except OSError:
        raise FileNotFoundError(f"C++ source not found: {source_file}")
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
    ret_kind, arg_kinds = parse_cpp_signature(text, arg_count)
    gpp = find_gpp()
    if not gpp:
        raise RuntimeError("C++ backend requested, no g++ or clang++ on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    os.makedirs(build_dir, exist_ok=True)
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function_name) or "fn"
    dll_path = os.path.join(build_dir, f"xylem_cpp_{safe}_{digest}.dll")
    base = [gpp, _CPP_OPT, f"-std={_CPP_STD}", "-shared"]
    command = base + ["-o", dll_path, source_file] + _link_flags()
    built = subprocess.run(command, capture_output=True, text=True)
    if built.returncode != 0:
        # Windows may lock a prior DLL; fall back to a unique output path.
        dll_path = os.path.join(build_dir, f"xylem_cpp_{safe}_{digest}_{os.getpid()}.dll")
        command = base + ["-o", dll_path, source_file] + _link_flags()
        built = subprocess.run(command, capture_output=True, text=True)
        if built.returncode != 0:
            raise RuntimeError(built.stderr.strip() or "C++ compile failed")
    import ctypes
    lib = ctypes.CDLL(dll_path)
    try:
        raw_fn = getattr(lib, function_name)
    except AttributeError:
        raise RuntimeError(
            f'C++ symbol {function_name} not exported; declare it extern "C"'
        )
    raw_fn.restype = _ret_ctype(ret_kind)
    raw_fn.argtypes = [_ctype(kind) for kind in arg_kinds]
    encoders = [_arg_encoder(kind) for kind in arg_kinds]
    decoder = _ret_decoder(ret_kind)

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


def call_cpp(source_file: str, function_name: str, args: list):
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
    fn = load_cpp(source_file, function_name, arg_count)
    return fn(*args)


_bench_libs = {}


def _struct_bench_source(source: str, ret_kind) -> str:
    """Adapt native_bench's scalar bench loop to a struct result: hold it in a
    struct, keep it in memory (not a register), and sink its first field.
    native_bench.py stays untouched, so C is unaffected."""
    name, fields, _kinds = ret_kind
    edits = [
        ("    double xy_r = 0;", f"    {name} xy_r{{}};"),
        ('"r,m"(xy_r)', '"m"(xy_r)'),
        ("*xy_sink = (double)xy_r;", f"*xy_sink = (double)xy_r.{fields[0]};"),
    ]
    for old, new in edits:
        if source.count(old) != 1:
            raise RuntimeError(f"C++ struct bench: native_bench output changed near {old!r}")
        source = source.replace(old, new)
    return source


def _cpp_bench_fn(resolved: str, function_name: str, ret_kind: str, arg_kinds: list):
    """Build (once per source digest) the bench-only DLL: the source plus a
    native timing loop (see native_bench.py). The load() DLL is not touched."""
    from . import native_bench
    _text, digest = _cached_source(resolved)
    key = (resolved, function_name, len(arg_kinds), digest)
    hit = _bench_libs.get(key)
    if hit is not None:
        return hit
    gpp = find_gpp()
    if not gpp:
        raise RuntimeError("C++ backend requested, no g++ or clang++ on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    os.makedirs(build_dir, exist_ok=True)
    safe = native_bench.safe_name(function_name)
    ret_type = "double" if ret_kind == "double" or isinstance(ret_kind, tuple) else "int"
    bench_src = os.path.join(build_dir, f"xylem_cppbench_{safe}_{digest}.cpp")
    source = native_bench.c_family_source(resolved, function_name, ret_type, arg_kinds, cplusplus=True)
    if isinstance(ret_kind, tuple):
        source = _struct_bench_source(source, ret_kind)
    with open(bench_src, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(source)
    base = [gpp, _CPP_OPT, f"-std={_CPP_STD}", "-shared"]
    built = None
    for suffix in ("", f"_{os.getpid()}"):
        # Windows may lock a prior DLL; fall back to a unique output path.
        dll_path = os.path.join(build_dir, f"xylem_cppbench_{safe}_{digest}{suffix}.dll")
        built = subprocess.run(base + ["-o", dll_path, bench_src] + _link_flags(), capture_output=True, text=True)
        if built.returncode == 0:
            break
    else:
        raise RuntimeError(built.stderr.strip() or "C++ bench compile failed")
    import ctypes
    bench_fn = native_bench.bind(ctypes.CDLL(dll_path))
    _bench_libs[key] = bench_fn
    return bench_fn


def time_cpp(source_file: str, function_name: str, cases: list):
    """Time calls only. Compile happens once and is not included.

    Same native loop as time_c (native_bench.py), timed with
    QueryPerformanceCounter inside the bench-only DLL.
    """
    if not cases:
        return None
    from . import native_bench
    arg_count = len(cases[0].get("args") or [])
    load_cpp(source_file, function_name, arg_count)
    entry = _loaded[(_resolve_path(source_file), function_name, arg_count)]
    arg_kinds = entry["arg_kinds"]
    bench_fn = _cpp_bench_fn(_resolve_path(source_file), function_name, entry["ret_kind"], arg_kinds)
    slots = ["f" if kind == "double" else "i" for kind in arg_kinds]
    return native_bench.measure(bench_fn, cases, slots)


def find_gpp():
    global _gpp_name
    if _gpp_name:
        return _gpp_name
    for name in ("g++", "clang++"):
        try:
            found = subprocess.run([name, "--version"], capture_output=True, text=True)
        except FileNotFoundError:
            continue
        if found.returncode == 0:
            _gpp_name = name
            return name
    return ""
