import atexit
import os
import re
import shutil
import subprocess

from . import harness_pool

from .java_caller import (
    MULTI_RET,
    _ARRAY_KIND,
    _Harness,
    _cached_source,
    _decode_result,
    _encode_arg,
    _file_ident,
    _harness_source,
    _resolve_path,
    find_java,
    find_javac,
    java_values_equal,
)

# Kotlin compiles to JVM bytecode, so this caller reuses the Java one: the
# same generated Java harness class (XylemHarness), the same tab-separated
# wire protocol, the same persistent JVM, and the same amortized timing with a
# JIT warm-up pass. Only the Kotlin-specific parts live here: finding kotlinc
# and kotlin-stdlib.jar, parsing a Kotlin signature, and compiling the source.
#
# Build: kotlinc compiles the source into classes/, javac compiles the Java
# harness against classes/ + kotlin-stdlib, and one JVM runs
# `java -cp classes;kotlin-stdlib.jar [pkg.]XylemHarness`. If kotlin-stdlib.jar
# can't be found, kotlinc builds a jar with `-include-runtime` instead and that
# jar goes on the classpath.
#
# Source convention: a top-level `fun` (not inside a class or object, not
# `private`), plus `// xylem:job` and `// xylem:function` markers. Top-level
# functions compile into a facade class named `<FileName>Kt`. The source is
# copied to XylemSource.kt in the build dir, so the facade is always
# XylemSourceKt whatever the original file is called, unless the file sets
# `@file:JvmName("Name")`. A `package` line is allowed; the harness joins it.
# `.kts` files are copied the same way and compiled as plain Kotlin, so they
# may only hold declarations (no top-level statements).
#
# Supported types: Int, Long, Short, Byte, Double, Float, Boolean (non-null;
# they compile to JVM primitives). `// xylem:returns optional_bool` on an
# integer return selects the tri-state, as in C, Rust, and Java.
#
# Multi-value returns: return a `Pair` or `Triple` of the supported types, or
# a `data class` (any arity, in componentN order) declared in the same file:
#     fun swap(a: Double, b: Double): Pair<Double, Double> = Pair(b, a)
#     data class Four(val a: Double, val b: Double, val c: Double, val d: Double)
# DoubleArray / IntArray / ... and Array<Double> are accepted too. The shared
# Java harness calls component1..componentN by reflection (arrays in index
# order) and replies `ok<TAB>m:<N><TAB>v1...<TAB>vN`; Python decodes each
# item with the scalar rule into a list (java_caller._decode_result via
# multivalue.decode_tagged) and kotlin_values_equal compares item by item.

_loaded = {}
_call_cache = {}
_kotlinc_name = None
_stdlib_path = None

_KOTLIN_TO_JAVA = {
    "Int": "int",
    "Long": "long",
    "Short": "short",
    "Byte": "byte",
    "Double": "double",
    "Float": "float",
    "Boolean": "boolean",
}

_JAVA_KINDS = {
    "int": "int",
    "long": "int",
    "short": "int",
    "byte": "int",
    "double": "float",
    "float": "float",
    "boolean": "bool",
}

_SOURCE_STEM = "XylemSource"

_KOTLIN_ARRAYS = {
    "DoubleArray": "float",
    "FloatArray": "float",
    "IntArray": "int",
    "LongArray": "int",
    "ShortArray": "int",
    "ByteArray": "int",
    "BooleanArray": "bool",
}

_TUPLE_ARITY = {"Pair": 2, "kotlin.Pair": 2, "Triple": 3, "kotlin.Triple": 3}


def kotlin_values_equal(result, expected) -> bool:
    """Same rules as Java: Kotlin Int/Long/Double are JVM int/long/double."""
    return java_values_equal(result, expected)


def _strip_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.DOTALL)
    return re.sub(r"//[^\n]*", "", text)


def _component_kind(kotlin_type: str) -> str:
    kotlin_type = kotlin_type.strip()
    if kotlin_type not in _KOTLIN_TO_JAVA:
        raise RuntimeError(f"Unsupported Kotlin multi-value item type: {kotlin_type}")
    return _JAVA_KINDS[_KOTLIN_TO_JAVA[kotlin_type]]


def _kotlin_multi_return(code: str, ret_type: str):
    """(ret_kind, accessors) for a Pair/Triple/data class/array return, or None."""
    if ret_type in _KOTLIN_ARRAYS:
        return _ARRAY_KIND + _KOTLIN_ARRAYS[ret_type], None
    generic = re.fullmatch(r"([A-Za-z_][\w.]*)<(.*)>", ret_type)
    if generic:
        base, params = generic.group(1), [p for p in generic.group(2).split(",")]
        if base in ("Array", "kotlin.Array") and len(params) == 1:
            return _ARRAY_KIND + _component_kind(params[0]), None
        arity = _TUPLE_ARITY.get(base)
        if arity is None or len(params) != arity:
            return None
        kinds = [_component_kind(p) for p in params]
        return kinds, [f"component{i + 1}" for i in range(arity)]
    data = re.search(r"\bdata\s+class\s+" + re.escape(ret_type) + r"\s*\(([^)]*)\)", code)
    if data is None:
        return None
    kinds = []
    for part in data.group(1).split(","):
        part = part.strip()
        if not part:
            continue
        _name, colon, kotlin_type = part.partition(":")
        if not colon:
            raise RuntimeError(f"Kotlin data class property not understood: {part}")
        kinds.append(_component_kind(kotlin_type.split("=", 1)[0]))
    if not kinds:
        raise RuntimeError(f"Kotlin data class {ret_type} has no properties")
    return kinds, [f"component{i + 1}" for i in range(len(kinds))]


def parse_kotlin_signature(text: str, function_name: str, arg_count: int):
    """Return (package, facade_class, ret_kind, java_ret, java_args, accessors).

    For a multi-value return, java_ret is java_caller.MULTI_RET, ret_kind is
    a list of kinds (Pair/Triple/data class) or "array:<kind>", and accessors
    lists the componentN names (None for arrays and scalars).
    """
    code = _strip_comments(text)
    package_match = re.search(r"^\s*package\s+([A-Za-z_][\w.]*)", code, re.MULTILINE)
    package = package_match.group(1) if package_match else ""
    jvm_name = re.search(r"@file\s*:\s*JvmName\s*\(\s*\"([A-Za-z_]\w*)\"\s*\)", code)
    facade = jvm_name.group(1) if jvm_name else _SOURCE_STEM + "Kt"
    # Top level means the `fun` starts its line with no indentation.
    pattern = re.compile(
        r"^((?:(?:public|internal|private|inline|tailrec|external)\s+)*)fun\s+"
        + re.escape(function_name)
        + r"\s*\(([^)]*)\)\s*(?::\s*([A-Za-z_][\w.]*(?:\s*<[^<>()=]*>)?\??))?",
        re.MULTILINE,
    )
    match = pattern.search(code)
    if match is None:
        raise RuntimeError(f"Kotlin source has no top-level fun {function_name}")
    if "private" in match.group(1).split():
        raise RuntimeError(f"Kotlin fun {function_name} must not be private")
    ret_type = match.group(3)
    if not ret_type:
        raise RuntimeError(f"Kotlin fun {function_name} needs an explicit return type")
    java_args = []
    for part in match.group(2).split(","):
        part = part.strip()
        if not part:
            continue
        name, colon, kotlin_type = part.partition(":")
        if not colon:
            raise RuntimeError(f"Kotlin parameter not understood: {part}")
        kotlin_type = kotlin_type.split("=", 1)[0].strip()
        name_bits = name.split()
        if not name_bits or name_bits[0] == "vararg":
            raise RuntimeError(f"Kotlin parameter not understood: {part}")
        if kotlin_type not in _KOTLIN_TO_JAVA:
            raise RuntimeError(f"Unsupported Kotlin signature type: {kotlin_type}")
        java_args.append(_KOTLIN_TO_JAVA[kotlin_type])
    accessors = None
    if ret_type in _KOTLIN_TO_JAVA:
        java_ret = _KOTLIN_TO_JAVA[ret_type]
        ret_kind = _JAVA_KINDS[java_ret]
    else:
        multi = _kotlin_multi_return(code, re.sub(r"\s+", "", ret_type))
        if multi is None:
            raise RuntimeError(f"Unsupported Kotlin signature type: {ret_type}")
        ret_kind, accessors = multi
        java_ret = MULTI_RET
    if len(java_args) != arg_count:
        raise RuntimeError(
            f"Kotlin fun has {len(java_args)} parameters, but {arg_count} were provided"
        )
    for line in text.splitlines():
        if line.strip() == "// xylem:returns optional_bool":
            if ret_kind != "int":
                raise RuntimeError("optional_bool needs an integer return in Kotlin")
            ret_kind = "optional_bool"
            break
    return package, facade, ret_kind, java_ret, java_args, accessors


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


def load_kotlin(source_file: str, function_name: str, arg_count: int):
    """Compile once with kotlinc (+ javac for the harness), start one JVM, return a callable.

    Does not download a Kotlin compiler or a JDK.
    """
    if not source_file:
        raise FileNotFoundError(f"Kotlin source not found: {source_file}")
    resolved = _resolve_path(source_file)
    try:
        ident = _file_ident(resolved)
    except OSError:
        raise FileNotFoundError(f"Kotlin source not found: {source_file}")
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
    package, facade, ret_kind, java_ret, java_args, accessors = parse_kotlin_signature(
        text, function_name, arg_count
    )
    if facade == "XylemHarness":
        raise RuntimeError("Kotlin JvmName XylemHarness is reserved for the harness")
    kotlinc = find_kotlinc()
    if not kotlinc:
        raise RuntimeError("Kotlin backend requested, no kotlinc on PATH")
    javac = find_javac()
    if not javac:
        raise RuntimeError("Kotlin backend requested, no javac on PATH (needed for the harness)")
    java = find_java()
    if not java:
        raise RuntimeError("Kotlin backend requested, no java on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function_name) or "fn"
    work_dir = os.path.join(build_dir, f"xylem_kotlin_{safe}_{digest}_{arg_count}")
    src_dir = os.path.join(work_dir, "src")
    classes_dir = os.path.join(work_dir, "classes")
    os.makedirs(src_dir, exist_ok=True)
    os.makedirs(classes_dir, exist_ok=True)
    src_copy = os.path.join(src_dir, _SOURCE_STEM + ".kt")
    with open(src_copy, "w", encoding="utf-8") as handle:
        handle.write(text)
    stdlib = find_kotlin_stdlib()
    if stdlib:
        kotlin_out = classes_dir
        command = [kotlinc, src_copy, "-nowarn", "-d", classes_dir]
        classpath = [classes_dir, stdlib]
    else:
        kotlin_out = os.path.join(work_dir, "source.jar")
        command = [kotlinc, src_copy, "-nowarn", "-include-runtime", "-d", kotlin_out]
        classpath = [kotlin_out, classes_dir]
    built = subprocess.run(command, capture_output=True, text=True)
    if built.returncode != 0 or not os.path.exists(kotlin_out):
        raise RuntimeError((built.stderr or built.stdout or "Kotlin compile failed").strip())
    harness_src = os.path.join(src_dir, "XylemHarness.java")
    with open(harness_src, "w", encoding="utf-8") as handle:
        handle.write(_harness_source(package, facade, function_name, java_ret, java_args, accessors))
    cp = os.pathsep.join(classpath)
    command = [javac, "-encoding", "UTF-8", "-nowarn", "-cp", cp, "-d", classes_dir, harness_src]
    built = subprocess.run(command, capture_output=True, text=True)
    if built.returncode != 0:
        raise RuntimeError((built.stderr or built.stdout or "Kotlin harness compile failed").strip())
    main_class = f"{package}.XylemHarness" if package else "XylemHarness"
    log_path = os.path.join(work_dir, f"harness_{os.getpid()}.stderr.log")
    harness = _Harness(java, cp, main_class, log_path)
    harness_pool.track(harness, lambda: _evict(live_key, harness))
    arg_kinds = [_JAVA_KINDS[java_type] for java_type in java_args]

    def wrapper(*args, _harness=harness, _kinds=arg_kinds, _ret=ret_kind):
        if harness_pool.evicted(_harness):
            return call_kotlin(source_file, function_name, list(args))
        encoded = [_encode_arg(item, kind) for item, kind in zip(args, _kinds)]
        return _decode_result(_harness.request(["\t".join(["call"] + encoded)]), _ret)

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


def call_kotlin(source_file: str, function_name: str, args: list):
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
    fn = load_kotlin(source_file, function_name, arg_count)
    return fn(*args)


def time_kotlin(source_file: str, function_name: str, cases: list):
    """Time calls only; same amortized strategy as time_java (warm-up, then 300 loops)."""
    if not cases:
        return None
    arg_count = len(cases[0].get("args") or [])
    load_kotlin(source_file, function_name, arg_count)
    entry = _loaded[(_resolve_path(source_file), function_name, arg_count)]
    kinds = entry["arg_kinds"]
    lines = []
    for case in cases:
        args = case.get("args") or []
        lines.append("\t".join(_encode_arg(item, kind) for item, kind in zip(args, kinds)))
    loops = 300
    us = entry["harness"].request([f"bench\t{loops}\t{len(lines)}"] + lines)
    return round(float(us), 3)


def find_kotlinc():
    """Path to kotlinc (kotlinc.bat on Windows; shutil.which honours PATHEXT), or ""."""
    global _kotlinc_name
    if _kotlinc_name:
        return _kotlinc_name
    _kotlinc_name = shutil.which("kotlinc") or shutil.which("kotlinc-jvm") or None
    return _kotlinc_name or ""


def find_kotlin_stdlib():
    """Path to kotlin-stdlib.jar, or "".

    Checks KOTLIN_HOME/lib, then <kotlinc dir>/../lib (the zip and SDKMAN
    layouts, following symlinks), then Scoop's apps/kotlin/current/lib for a
    kotlinc found through the Scoop shims folder.
    """
    global _stdlib_path
    if _stdlib_path is not None:
        return _stdlib_path
    candidates = []
    home = os.environ.get("KOTLIN_HOME")
    if home:
        candidates.append(os.path.join(home, "lib"))
    kotlinc = find_kotlinc()
    if kotlinc:
        bin_dir = os.path.dirname(os.path.realpath(kotlinc))
        candidates.append(os.path.join(bin_dir, os.pardir, "lib"))
        if os.path.basename(bin_dir).lower() == "shims":
            candidates.append(os.path.join(bin_dir, os.pardir, "apps", "kotlin", "current", "lib"))
    found = ""
    for lib_dir in candidates:
        jar = os.path.normpath(os.path.join(lib_dir, "kotlin-stdlib.jar"))
        if os.path.isfile(jar):
            found = jar
            break
    _stdlib_path = found
    return found
