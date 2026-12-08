import atexit
import hashlib
import math
import os
import re
import stat
import subprocess

from . import harness_pool

# Java compiles in one step (javac -> .class) and runs in another (java). As
# with Go, each loaded function gets a small harness class, compiled next to
# the source class, that stays running in one JVM and answers one line per
# call. JVM startup (~100 ms) and JIT warm-up are paid once per load, not per
# call. Timing runs inside the JVM after a warm-up pass, so bench numbers
# exclude the pipe and startup, the same way C/Rust timing excludes ctypes
# encode.
#
# Source convention: Foo.java holds `public class Foo` (class name matches the
# file name) with the function as a `static` method, plus `// xylem:job` and
# `// xylem:function` markers. A `package` line is allowed; the harness joins
# the same package. Supported types: int, long, short, byte, double, float,
# boolean. `// xylem:returns optional_bool` on an int return selects the
# tri-state (1 true, 0 false, -1 None), as in C and Rust.
#
# Wire protocol (no JSON library in the JDK): one tab-separated line per
# request. `call<TAB>a0<TAB>a1...` or `bench<TAB>loops<TAB>ncases` followed by
# ncases lines of args. Replies are `ok<TAB>value` or `err<TAB>message`.
#
# Multi-value returns: declare a `record` in the source and return it, e.g.
#     record Pair2(double a, double b) {}
#     public static Pair2 swap(double a, double b) { return new Pair2(b, a); }
# (nested in the class or top-level in the same file; components must be the
# supported types above or their boxed forms). A primitive or boxed array
# (`double[]`, `Double[]`) is accepted too. The harness enumerates record
# components in declaration order (array elements in index order) and replies
# `ok<TAB>m:<N><TAB>v1...<TAB>vN`; Python decodes each item with the scalar
# rule for its type (multivalue.decode_tagged) into a list, and
# java_values_equal compares lists item by item (multivalue.compare).

from . import multivalue

_loaded = {}
_source_meta = {}
_resolve_cache = {}
_call_cache = {}
_java_name = None
_javac_name = None

_HARNESS_VERSION = "2"   # 2: multi-value (record / array) replies

_JAVA_TYPES = {
    "int": "int",
    "long": "int",
    "short": "int",
    "byte": "int",
    "double": "float",
    "float": "float",
    "boolean": "bool",
}

# Boxed forms, accepted only as record components and array elements.
_JAVA_BOXED = {
    "Integer": "int",
    "Long": "int",
    "Short": "int",
    "Byte": "int",
    "Double": "float",
    "Float": "float",
    "Boolean": "bool",
}

# Harness return type for multi-value functions: the result is held as an
# Object and enumerated by reflection, so the harness never names the user's
# record type (which may be nested or package-private).
MULTI_RET = "Object"
_ARRAY_KIND = "array:"

_PARSE = {
    "int": "Integer.parseInt({s})",
    "long": "Long.parseLong({s})",
    "short": "Short.parseShort({s})",
    "byte": "Byte.parseByte({s})",
    "double": "Double.parseDouble({s})",
    "float": "Float.parseFloat({s})",
    "boolean": "Boolean.parseBoolean({s})",
}

_HARNESS = """@PACKAGE@
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

public final class XylemHarness {
    static volatile @RET@ sink;

    static final class Args {
@FIELDS@    }

    static Args prepare(String[] raw, int offset) {
        if (raw.length - offset != @COUNT@) {
            throw new IllegalArgumentException("expected @COUNT@ args, got " + (raw.length - offset));
        }
        Args p = new Args();
@PREPARE@        return p;
    }

    static @RET@ invoke(Args p) {
        return @CLASS@.@FUNCTION@(@CALL@);
    }

    static String format(@RET@ r) throws Exception {
        return @FORMAT@;
    }

    // Multi-value results: accessor names in declaration order (record
    // components, Kotlin componentN), or null when only arrays are expected.
    static final String[] ACCESSORS = @ACCESSORS@;
    static java.lang.reflect.Method[] accessors;

    static String item(Object v) {
        if (v instanceof Double) {
            return Double.toString((Double) v);
        }
        if (v instanceof Float) {
            return Double.toString(((Float) v).doubleValue());
        }
        return String.valueOf(v);
    }

    static java.lang.reflect.Method lookup(Class<?> c, String name) throws NoSuchMethodException {
        java.lang.reflect.Method m;
        try {
            m = c.getMethod(name);
        } catch (NoSuchMethodException e) {
            m = c.getDeclaredMethod(name);
        }
        try {
            m.setAccessible(true);
        } catch (RuntimeException e) {
            // Public accessor on an accessible class still works without it.
        }
        return m;
    }

    static String formatMulti(Object r) throws Exception {
        if (r == null) {
            throw new NullPointerException("multi-value return was null");
        }
        StringBuilder out = new StringBuilder();
        if (r.getClass().isArray()) {
            int n = java.lang.reflect.Array.getLength(r);
            out.append("m:").append(n);
            for (int i = 0; i < n; i++) {
                out.append('\\t').append(item(java.lang.reflect.Array.get(r, i)));
            }
            return out.toString();
        }
        if (ACCESSORS == null) {
            throw new IllegalStateException("expected an array return, got " + r.getClass().getName());
        }
        if (accessors == null) {
            java.lang.reflect.Method[] found = new java.lang.reflect.Method[ACCESSORS.length];
            for (int i = 0; i < ACCESSORS.length; i++) {
                found[i] = lookup(r.getClass(), ACCESSORS[i]);
            }
            accessors = found;
        }
        out.append("m:").append(accessors.length);
        for (java.lang.reflect.Method m : accessors) {
            out.append('\\t').append(item(m.invoke(r)));
        }
        return out.toString();
    }

    static String clean(String s) {
        return s == null ? "null" : s.replace('\\t', ' ').replace('\\r', ' ').replace('\\n', ' ');
    }

    public static void main(String[] argv) throws Exception {
        PrintStream protocol = new PrintStream(System.out, false, "UTF-8");
        // Anything the function prints goes to stderr, not over the result.
        System.setOut(System.err);
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String line;
        while ((line = in.readLine()) != null) {
            if (line.isEmpty()) {
                continue;
            }
            String[] parts = line.split("\\t", -1);
            String reply;
            try {
                if (parts[0].equals("bench")) {
                    int loops = Math.max(1, Integer.parseInt(parts[1]));
                    int n = Integer.parseInt(parts[2]);
                    Args[] prepared = new Args[n];
                    for (int i = 0; i < n; i++) {
                        String caseLine = in.readLine();
                        if (caseLine == null) {
                            throw new IllegalStateException("bench input ended early");
                        }
                        prepared[i] = prepare(caseLine.isEmpty() ? new String[0] : caseLine.split("\\t", -1), 0);
                    }
                    // Warm-up: let the JIT compile the call path before timing.
                    for (int w = 0; w < loops; w++) {
                        for (Args p : prepared) {
                            sink = invoke(p);
                        }
                    }
                    long start = System.nanoTime();
                    for (int i = 0; i < loops; i++) {
                        for (Args p : prepared) {
                            sink = invoke(p);
                        }
                    }
                    long elapsed = System.nanoTime() - start;
                    double us = elapsed / 1000.0 / ((double) loops * Math.max(1, n));
                    reply = "ok\\t" + Double.toString(us);
                } else if (parts[0].equals("call")) {
                    reply = "ok\\t" + format(invoke(prepare(parts, 1)));
                } else {
                    reply = "err\\tunknown op " + clean(parts[0]);
                }
            } catch (Throwable t) {
                Throwable cause = t;
                while (cause.getCause() != null) {
                    cause = cause.getCause();
                }
                reply = "err\\t" + clean(cause.toString());
            }
            protocol.print(reply);
            protocol.print('\\n');
            protocol.flush();
        }
    }
}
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
        raise FileNotFoundError(f"Java source not found: {path}")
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


def _java_params(params: str, what: str) -> list:
    """[(type, name)] from a Java parameter or record component list."""
    out = []
    for part in params.split(","):
        part = part.strip()
        if not part:
            continue
        bits = [bit for bit in part.split() if bit != "final"]
        if len(bits) != 2:
            raise RuntimeError(f"Java {what} not understood: {part}")
        out.append((bits[0], bits[1]))
    return out


def _java_multi_return(text: str, ret_type: str):
    """(ret_kind, accessors) for a record or array return, or None if neither.

    ret_kind is a list of per-component kinds for a record, or
    "array:<kind>" for an array; accessors are the record component names.
    """
    if ret_type.endswith("[]"):
        elem = ret_type[:-2]
        kind = _JAVA_TYPES.get(elem) or _JAVA_BOXED.get(elem)
        if kind is None:
            raise RuntimeError(f"Unsupported Java array element type: {elem}")
        return _ARRAY_KIND + kind, None
    record = re.search(r"\brecord\s+" + re.escape(ret_type) + r"\s*\(([^)]*)\)", text)
    if record is None:
        return None
    components = _java_params(record.group(1), "record component")
    if not components:
        raise RuntimeError(f"Java record {ret_type} has no components")
    kinds = []
    for java_type, _name in components:
        kind = _JAVA_TYPES.get(java_type) or _JAVA_BOXED.get(java_type)
        if kind is None:
            raise RuntimeError(f"Unsupported Java record component type: {java_type}")
        kinds.append(kind)
    return kinds, [name for _type, name in components]


def parse_java_signature(text: str, class_name: str, function_name: str, arg_count: int):
    """Return (package, ret_kind, ret_type, arg_types, accessors) from the Java source.

    For a multi-value return, ret_type is MULTI_RET, ret_kind is a list of
    kinds (record) or "array:<kind>", and accessors lists the record component
    names (None for arrays and scalars).
    """
    if not re.search(r"\bclass\s+" + re.escape(class_name) + r"\b", text):
        raise RuntimeError(
            f"Java source must declare class {class_name} to match its file name"
        )
    package_match = re.search(r"^\s*package\s+([A-Za-z_][\w.]*)\s*;", text, re.MULTILINE)
    package = package_match.group(1) if package_match else ""
    pattern = re.compile(
        r"\bstatic\s+(?:(?:public|protected|final|strictfp|synchronized)\s+)*"
        r"([A-Za-z_]\w*(?:\s*\[\s*\])?)\s+" + re.escape(function_name) + r"\s*\(([^)]*)\)"
    )
    match = pattern.search(text)
    if match is None:
        raise RuntimeError(f"Java source has no static method {function_name}")
    if re.search(r"\bprivate\b[^;{()]*\b" + re.escape(function_name) + r"\s*\(", text):
        raise RuntimeError(f"Java method {function_name} must not be private")
    arg_types = [java_type for java_type, _name in _java_params(match.group(2), "parameter")]
    ret_type = re.sub(r"\s+", "", match.group(1))
    for java_type in arg_types:
        if java_type not in _JAVA_TYPES:
            raise RuntimeError(f"Unsupported Java signature type: {java_type}")
    accessors = None
    if ret_type in _JAVA_TYPES:
        ret_kind = _JAVA_TYPES[ret_type]
    else:
        multi = _java_multi_return(text, ret_type)
        if multi is None:
            raise RuntimeError(f"Unsupported Java signature type: {ret_type}")
        ret_kind, accessors = multi
        ret_type = MULTI_RET
    if len(arg_types) != arg_count:
        raise RuntimeError(
            f"Java method has {len(arg_types)} parameters, but {arg_count} were provided"
        )
    for line in text.splitlines():
        if line.strip() == "// xylem:returns optional_bool":
            if ret_kind != "int":
                raise RuntimeError("optional_bool needs an integer return in Java")
            ret_kind = "optional_bool"
            break
    return package, ret_kind, ret_type, arg_types, accessors


def _java_format(ret_type: str) -> str:
    if ret_type == MULTI_RET:
        return "formatMulti(r)"
    if ret_type == "double":
        return "Double.toString(r)"
    if ret_type == "float":
        # Widen so Python sees the float's exact value, like ctypes c_float.
        return "Double.toString((double) r)"
    return "String.valueOf(r)"


def _harness_source(package: str, class_name: str, function_name: str,
                    ret_type: str, arg_types: list, accessors=None) -> str:
    if accessors:
        names = ", ".join('"' + name + '"' for name in accessors)
        accessors_src = "new String[] {" + names + "}"
    else:
        accessors_src = "null"
    fields = "".join(f"        {t} a{i};\n" for i, t in enumerate(arg_types))
    prepare = "".join(
        f"        p.a{i} = " + _PARSE[t].format(s=f"raw[offset + {i}].trim()") + ";\n"
        for i, t in enumerate(arg_types)
    )
    call = ", ".join(f"p.a{i}" for i in range(len(arg_types)))
    return (
        _HARNESS.replace("@PACKAGE@", f"package {package};\n" if package else "")
        .replace("@FIELDS@", fields)
        .replace("@PREPARE@", prepare)
        .replace("@COUNT@", str(len(arg_types)))
        .replace("@RET@", ret_type)
        .replace("@CLASS@", class_name)
        .replace("@FUNCTION@", function_name)
        .replace("@CALL@", call)
        .replace("@FORMAT@", _java_format(ret_type))
        .replace("@ACCESSORS@", accessors_src)
    )


def _encode_arg(item, kind: str) -> str:
    if kind == "float":
        if item is None:
            return "NaN"
        value = float(item)
        if math.isnan(value):
            return "NaN"
        if math.isinf(value):
            return "Infinity" if value > 0 else "-Infinity"
        return repr(value)
    if item is None:
        raise TypeError("None arg is only supported on float Java backends")
    if kind == "bool":
        return "true" if item else "false"
    return str(int(item))


def _decode_result(raw: str, kind):
    """Decode one reply. kind is a scalar kind, a list of per-item kinds
    (record / Pair / data class), or "array:<kind>"."""
    if isinstance(kind, list):
        if not raw.startswith(multivalue.MULTI_TAG):
            raise RuntimeError(f"expected a multi-value reply, got {raw!r}")
        items = multivalue.decode_tagged(raw, str)
        if len(items) != len(kind):
            raise RuntimeError(f"expected {len(kind)} values, got {len(items)}")
        return [_decode_scalar(item, k) for item, k in zip(items, kind)]
    if kind.startswith(_ARRAY_KIND):
        if not raw.startswith(multivalue.MULTI_TAG):
            raise RuntimeError(f"expected a multi-value reply, got {raw!r}")
        elem = kind[len(_ARRAY_KIND):]
        return multivalue.decode_tagged(raw, lambda item: _decode_scalar(item, elem))
    return _decode_scalar(raw, kind)


def _decode_scalar(raw: str, kind: str):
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
        return raw == "true"
    if kind == "float":
        result = float(raw)
        if math.isnan(result):
            return None
        if result.is_integer() and abs(result) < 2**53:
            return int(result)
        return result
    return int(raw)


class _Harness:
    def __init__(self, java: str, classpath: str, main_class: str, log_path: str):
        self.log_path = log_path
        harness_pool.make_room()
        self.log = open(log_path, "w", encoding="utf-8")
        self.proc = subprocess.Popen(
            [java, "-Dfile.encoding=UTF-8", "-cp", classpath, main_class],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=self.log,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )

    def request(self, lines: list) -> str:
        harness_pool.touch(self)
        if self.proc.poll() is not None:
            raise RuntimeError(f"Java harness exited: {self._tail()}")
        try:
            self.proc.stdin.write("".join(line + "\n" for line in lines))
            self.proc.stdin.flush()
            reply = self.proc.stdout.readline()
        except OSError as e:
            raise RuntimeError(f"Java harness pipe failed: {e}")
        if not reply:
            self.proc.wait()
            raise RuntimeError(f"Java harness exited: {self._tail()}")
        status, _tab, value = reply.rstrip("\r\n").partition("\t")
        if status != "ok":
            raise RuntimeError(value or reply.strip())
        return value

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


def java_values_equal(result, expected) -> bool:
    """Exact match for ints, booleans, and None; allow tiny float noise.

    Java int/long wrap on overflow where Python ints do not; a wrapped result
    simply fails the exact int match, which is the honest outcome. Lists
    (multi-value results) compare item by item with the same rule.
    """
    return multivalue.compare(result, expected, _java_scalar_equal)


def _java_scalar_equal(result, expected) -> bool:
    if result == expected:
        return True
    if result is None or expected is None:
        return False
    try:
        return math.isclose(float(result), float(expected), rel_tol=0.0, abs_tol=1e-12)
    except (TypeError, ValueError):
        return False


def load_java(source_file: str, function_name: str, arg_count: int):
    """Compile once with javac, start one JVM, and return a callable.

    Does not download a JDK.
    """
    if not source_file:
        raise FileNotFoundError(f"Java source not found: {source_file}")
    resolved = _resolve_path(source_file)
    try:
        ident = _file_ident(resolved)
    except OSError:
        raise FileNotFoundError(f"Java source not found: {source_file}")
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
    class_name = os.path.splitext(os.path.basename(resolved))[0]
    if not class_name.isidentifier():
        raise RuntimeError(f"Java file name is not a valid class name: {class_name}")
    if class_name == "XylemHarness":
        raise RuntimeError("Java class name XylemHarness is reserved for the harness")
    package, ret_kind, ret_type, arg_types, accessors = parse_java_signature(
        text, class_name, function_name, arg_count
    )
    javac = find_javac()
    if not javac:
        raise RuntimeError("Java backend requested, no javac on PATH")
    java = find_java()
    if not java:
        raise RuntimeError("Java backend requested, no java on PATH")
    build_dir = os.path.join(os.getcwd(), "build")
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function_name) or "fn"
    work_dir = os.path.join(build_dir, f"xylem_java_{safe}_{digest}_{arg_count}")
    src_dir = os.path.join(work_dir, "src")
    classes_dir = os.path.join(work_dir, "classes")
    os.makedirs(src_dir, exist_ok=True)
    os.makedirs(classes_dir, exist_ok=True)
    src_copy = os.path.join(src_dir, class_name + ".java")
    with open(src_copy, "w", encoding="utf-8") as handle:
        handle.write(text)
    harness_src = os.path.join(src_dir, "XylemHarness.java")
    with open(harness_src, "w", encoding="utf-8") as handle:
        handle.write(_harness_source(package, class_name, function_name, ret_type, arg_types, accessors))
    command = [javac, "-encoding", "UTF-8", "-nowarn", "-d", classes_dir, src_copy, harness_src]
    built = subprocess.run(command, capture_output=True, text=True)
    if built.returncode != 0:
        raise RuntimeError((built.stderr or built.stdout or "Java compile failed").strip())
    main_class = f"{package}.XylemHarness" if package else "XylemHarness"
    log_path = os.path.join(work_dir, f"harness_{os.getpid()}.stderr.log")
    harness = _Harness(java, classes_dir, main_class, log_path)
    harness_pool.track(harness, lambda: _evict(live_key, harness))
    arg_kinds = [_JAVA_TYPES[java_type] for java_type in arg_types]

    def wrapper(*args, _harness=harness, _kinds=arg_kinds, _ret=ret_kind):
        if harness_pool.evicted(_harness):
            return call_java(source_file, function_name, list(args))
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


def call_java(source_file: str, function_name: str, args: list):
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
    fn = load_java(source_file, function_name, arg_count)
    return fn(*args)


def time_java(source_file: str, function_name: str, cases: list):
    """Time calls only. javac, JVM startup, and the pipe are not included.

    Amortized: one JVM parses the arguments once, runs one full warm-up pass
    so the JIT has compiled the call path, then times `loops` passes over all
    cases, matching time_go and time_c (loops = 300, microseconds per call).
    """
    if not cases:
        return None
    arg_count = len(cases[0].get("args") or [])
    load_java(source_file, function_name, arg_count)
    entry = _loaded[(_resolve_path(source_file), function_name, arg_count)]
    kinds = entry["arg_kinds"]
    lines = []
    for case in cases:
        args = case.get("args") or []
        lines.append("\t".join(_encode_arg(item, kind) for item, kind in zip(args, kinds)))
    loops = 300
    us = entry["harness"].request([f"bench\t{loops}\t{len(lines)}"] + lines)
    return round(float(us), 3)


def _find_tool(name: str) -> str:
    try:
        found = subprocess.run([name, "-version"], capture_output=True, text=True)
    except (FileNotFoundError, OSError):
        return ""
    return name if found.returncode == 0 else ""


def find_javac():
    global _javac_name
    if _javac_name:
        return _javac_name
    _javac_name = _find_tool("javac") or None
    return _javac_name or ""


def find_java():
    global _java_name
    if _java_name:
        return _java_name
    _java_name = _find_tool("java") or None
    return _java_name or ""
