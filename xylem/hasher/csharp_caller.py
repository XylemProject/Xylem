import atexit
import hashlib
import math
import os
import re
import shutil
import stat
import subprocess

from . import harness_pool

# C# runs on .NET. Like Java, it has a heavy runtime that should start once.
# For each loaded function, load_cs writes a tiny console project: a copy of
# the source, a generated XylemHarness.cs, and a .csproj. It builds the
# project once with `dotnet build -c Release` and starts one
# `dotnet XylemHarness.dll` process that answers one line per call. .NET
# startup and the build are paid once per load, not per call. Timing runs
# inside the process after a warm-up pass, so tiered JIT has promoted the
# call path, the same way time_java works.
#
# Why not `dotnet run` per call: it re-checks the build every time (seconds
# per call). Why not dotnet-script: it is an extra global tool that is not part
# of the SDK, and its Roslyn scripting startup is heavier still. Why not csc:
# newer SDKs don't put it on PATH.
#
# Source convention: Foo.cs holds a class with the function as a `static`
# method that is not `private`, plus `// xylem:job` and `// xylem:function`
# markers. The class is `Xylem` unless `// xylem:class Name` says otherwise.
# A namespace (block or file-scoped) is allowed; the harness uses the
# fully qualified name. Supported types: int, long, short, byte, double,
# float, bool. `// xylem:returns optional_bool` on an integer return selects
# the tri-state (1 true, 0 false, -1 None), as in C, Rust, and Java.
#
# Wire protocol, the same as Java's: one tab-separated line per request.
# `call<TAB>a0<TAB>a1...` or `bench<TAB>loops<TAB>ncases` followed by ncases
# lines of args. Replies are `ok<TAB>value` or `err<TAB>message`.
#
# Multi-value returns: return a value tuple of the supported types, e.g.
#     public static (double, double) Swap(double a, double b) => (b, a);
# (element names such as `(double x, double y)` are allowed). A
# single-dimension array (`double[]`) is accepted too. The harness enumerates
# the tuple through System.Runtime.CompilerServices.ITuple (arrays in index
# order) and replies `ok<TAB>m:<N><TAB>v1...<TAB>vN`; Python decodes each
# item with the scalar rule for its type (multivalue.decode_tagged) into a
# list, and cs_values_equal compares lists item by item (multivalue.compare).

from . import multivalue

_ARRAY_KIND = "array:"

_loaded = {}
_source_meta = {}
_resolve_cache = {}
_call_cache = {}
_dotnet_name = None
_target_framework = None

_HARNESS_VERSION = "2"   # 2: multi-value (value tuple / array) replies
_DEFAULT_CLASS = "Xylem"

_CS_TYPES = {
    "int": "int",
    "long": "int",
    "short": "int",
    "byte": "int",
    "double": "float",
    "float": "float",
    "bool": "bool",
}

_PARSE = {
    "int": "int.Parse({s}, NumberStyles.Integer, Inv)",
    "long": "long.Parse({s}, NumberStyles.Integer, Inv)",
    "short": "short.Parse({s}, NumberStyles.Integer, Inv)",
    "byte": "byte.Parse({s}, NumberStyles.Integer, Inv)",
    "double": "double.Parse({s}, NumberStyles.Float, Inv)",
    "float": "float.Parse({s}, NumberStyles.Float, Inv)",
    "bool": "bool.Parse({s})",
}

_CSPROJ = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>@TFM@</TargetFramework>
    <AssemblyName>XylemHarness</AssemblyName>
    <RootNamespace>XylemHarnessNs</RootNamespace>
    <Nullable>disable</Nullable>
    <ImplicitUsings>disable</ImplicitUsings>
    <AllowUnsafeBlocks>true</AllowUnsafeBlocks>
    <InvariantGlobalization>true</InvariantGlobalization>
    <TreatWarningsAsErrors>false</TreatWarningsAsErrors>
    <NoWarn>$(NoWarn);CS1591;CS8981</NoWarn>
    <StartupObject>XylemHarnessNs.XylemHarness</StartupObject>
  </PropertyGroup>
</Project>
"""

_HARNESS = """using System;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Text;

namespace XylemHarnessNs
{
    public static class XylemHarness
    {
        static readonly CultureInfo Inv = CultureInfo.InvariantCulture;
        static @RET@ sink;

        sealed class Args
        {
@FIELDS@        }

        static Args Prepare(string[] raw, int offset)
        {
            if (raw.Length - offset != @COUNT@)
            {
                throw new ArgumentException("expected @COUNT@ args, got " + (raw.Length - offset));
            }
            Args p = new Args();
@PREPARE@            return p;
        }

        static @RET@ Invoke(Args p)
        {
            return @TARGET@(@CALL@);
        }

        static string Format(@RET@ r)
        {
            return @FORMAT@;
        }

        static string Item(object v)
        {
            if (v is double d)
            {
                return d.ToString("R", Inv);
            }
            if (v is float f)
            {
                return ((double)f).ToString("R", Inv);
            }
            if (v is bool b)
            {
                return b ? "true" : "false";
            }
            return Convert.ToString(v, Inv);
        }

        // Multi-value results: a value tuple (via ITuple) or an array, as
        // `m:<N>` followed by N tab-separated items.
        static string FormatMulti(object r)
        {
            if (r == null)
            {
                throw new NullReferenceException("multi-value return was null");
            }
            var sb = new StringBuilder();
            if (r is System.Runtime.CompilerServices.ITuple t)
            {
                sb.Append("m:").Append(t.Length.ToString(Inv));
                for (int i = 0; i < t.Length; i++)
                {
                    sb.Append('\\t').Append(Item(t[i]));
                }
                return sb.ToString();
            }
            if (r is Array a)
            {
                sb.Append("m:").Append(a.Length.ToString(Inv));
                foreach (object v in a)
                {
                    sb.Append('\\t').Append(Item(v));
                }
                return sb.ToString();
            }
            throw new InvalidOperationException("not a tuple or array: " + r.GetType().FullName);
        }

        static string Clean(string s)
        {
            return s == null ? "null" : s.Replace('\\t', ' ').Replace('\\r', ' ').Replace('\\n', ' ');
        }

        public static int Main(string[] argv)
        {
            var utf8 = new UTF8Encoding(false);
            var protocol = new StreamWriter(Console.OpenStandardOutput(), utf8);
            protocol.AutoFlush = false;
            protocol.NewLine = "\\n";
            // Anything the function prints goes to stderr, not over the result.
            Console.SetOut(Console.Error);
            var input = new StreamReader(Console.OpenStandardInput(), utf8);
            string line;
            while ((line = input.ReadLine()) != null)
            {
                line = line.TrimEnd('\\r');
                if (line.Length == 0)
                {
                    continue;
                }
                string[] parts = line.Split('\\t');
                string reply;
                try
                {
                    if (parts[0] == "bench")
                    {
                        int loops = Math.Max(1, int.Parse(parts[1], Inv));
                        int n = int.Parse(parts[2], Inv);
                        Args[] prepared = new Args[n];
                        for (int i = 0; i < n; i++)
                        {
                            string caseLine = input.ReadLine();
                            if (caseLine == null)
                            {
                                throw new InvalidOperationException("bench input ended early");
                            }
                            caseLine = caseLine.TrimEnd('\\r');
                            prepared[i] = Prepare(caseLine.Length == 0 ? new string[0] : caseLine.Split('\\t'), 0);
                        }
                        // Warm-up: let tiered JIT promote the call path before timing.
                        for (int w = 0; w < loops; w++)
                        {
                            foreach (Args p in prepared)
                            {
                                sink = Invoke(p);
                            }
                        }
                        long start = Stopwatch.GetTimestamp();
                        for (int i = 0; i < loops; i++)
                        {
                            foreach (Args p in prepared)
                            {
                                sink = Invoke(p);
                            }
                        }
                        long elapsed = Stopwatch.GetTimestamp() - start;
                        double us = elapsed * 1000000.0 / Stopwatch.Frequency / ((double)loops * Math.Max(1, n));
                        reply = "ok\\t" + us.ToString("R", Inv);
                    }
                    else if (parts[0] == "call")
                    {
                        reply = "ok\\t" + Format(Invoke(Prepare(parts, 1)));
                    }
                    else
                    {
                        reply = "err\\tunknown op " + Clean(parts[0]);
                    }
                }
                catch (Exception e)
                {
                    Exception cause = e;
                    while (cause.InnerException != null)
                    {
                        cause = cause.InnerException;
                    }
                    reply = "err\\t" + Clean(cause.GetType().Name + ": " + cause.Message);
                }
                protocol.Write(reply);
                protocol.Write('\\n');
                protocol.Flush();
            }
            return 0;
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
        raise FileNotFoundError(f"C# source not found: {path}")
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
    text = data.decode("utf-8-sig")
    _source_meta[resolved] = (ident, text, digest)
    return text, digest


def _strip_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.DOTALL)
    return re.sub(r"//[^\n]*", "", text)


def _cs_multi_return(ret_type: str):
    """(harness ret_type, ret_kind) for a value tuple or array return.

    ret_kind is a list of per-element kinds for a tuple, "array:<kind>" for
    an array. Raises for anything else.
    """
    compact = re.sub(r"\s+", "", ret_type)
    if compact.endswith("[]") and compact[:-2] in _CS_TYPES:
        return compact, _ARRAY_KIND + _CS_TYPES[compact[:-2]]
    if ret_type.startswith("(") and ret_type.endswith(")"):
        kinds = []
        for part in ret_type[1:-1].split(","):
            bits = part.split()
            if not bits or len(bits) > 2 or bits[0] not in _CS_TYPES:
                raise RuntimeError(f"Unsupported C# tuple element: {part.strip()}")
            kinds.append(_CS_TYPES[bits[0]])
        if len(kinds) < 2:
            raise RuntimeError(f"C# tuple return needs at least 2 elements: {ret_type}")
        return " ".join(ret_type.split()), kinds
    raise RuntimeError(f"Unsupported C# signature type: {ret_type}")


def parse_cs_signature(text: str, function_name: str, arg_count: int):
    """Return (target, ret_kind, ret_type, arg_types) from the C# source.

    target is the fully qualified method, e.g. global::My.Ns.Xylem.Add.
    For a multi-value return, ret_type is the tuple/array type as written and
    ret_kind is a list of kinds (tuple) or "array:<kind>" (array).
    """
    class_name = _DEFAULT_CLASS
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("// xylem:class "):
            class_name = stripped[len("// xylem:class "):].strip()
            break
    if not re.fullmatch(r"[A-Za-z_]\w*", class_name):
        raise RuntimeError(f"C# xylem:class is not a valid class name: {class_name}")
    code = _strip_comments(text)
    if not re.search(r"\bclass\s+" + re.escape(class_name) + r"\b", code):
        raise RuntimeError(
            f"C# source must declare class {class_name} (set it with // xylem:class Name)"
        )
    namespace_match = re.search(r"^\s*namespace\s+([A-Za-z_][\w.]*)", code, re.MULTILINE)
    namespace = namespace_match.group(1) if namespace_match else ""
    pattern = re.compile(
        r"((?:\b(?:public|internal|private|protected|static|unsafe|new)\s+)*)"
        r"(\([^()]*\)|\b[A-Za-z_]\w*(?:\s*\[\s*\])?)\s+" + re.escape(function_name) + r"\s*\(([^)]*)\)"
    )
    match = None
    for candidate in pattern.finditer(code):
        if "static" in candidate.group(1).split():
            match = candidate
            break
    if match is None:
        raise RuntimeError(f"C# source has no static method {function_name}")
    modifiers = match.group(1).split()
    if "private" in modifiers and "protected" not in modifiers:
        raise RuntimeError(f"C# method {function_name} must not be private")
    if "protected" in modifiers and "internal" not in modifiers:
        raise RuntimeError(f"C# method {function_name} must not be protected")
    arg_types = []
    for part in match.group(3).split(","):
        part = part.strip()
        if not part:
            continue
        part = part.split("=", 1)[0].strip()
        bits = part.split()
        if len(bits) != 2:
            raise RuntimeError(f"C# parameter not understood: {part}")
        arg_types.append(bits[0])
    ret_type = match.group(2)
    for cs_type in arg_types:
        if cs_type not in _CS_TYPES:
            raise RuntimeError(f"Unsupported C# signature type: {cs_type}")
    if ret_type in _CS_TYPES:
        ret_kind = _CS_TYPES[ret_type]
    else:
        ret_type, ret_kind = _cs_multi_return(ret_type)
    if len(arg_types) != arg_count:
        raise RuntimeError(
            f"C# method has {len(arg_types)} parameters, but {arg_count} were provided"
        )
    for line in text.splitlines():
        if line.strip() == "// xylem:returns optional_bool":
            if ret_kind != "int":
                raise RuntimeError("optional_bool needs an integer return in C#")
            ret_kind = "optional_bool"
            break
    prefix = f"global::{namespace}." if namespace else "global::"
    return f"{prefix}{class_name}.{function_name}", ret_kind, ret_type, arg_types


def _cs_format(ret_type: str) -> str:
    if ret_type not in _CS_TYPES:
        return "FormatMulti(r)"
    if ret_type == "double":
        return 'r.ToString("R", Inv)'
    if ret_type == "float":
        # Widen so Python sees the float's exact value, like ctypes c_float.
        return '((double)r).ToString("R", Inv)'
    if ret_type == "bool":
        return 'r ? "true" : "false"'
    return "r.ToString(Inv)"


def _harness_source(target: str, ret_type: str, arg_types: list) -> str:
    fields = "".join(f"            public {t} a{i};\n" for i, t in enumerate(arg_types))
    prepare = "".join(
        f"            p.a{i} = " + _PARSE[t].format(s=f"raw[offset + {i}].Trim()") + ";\n"
        for i, t in enumerate(arg_types)
    )
    call = ", ".join(f"p.a{i}" for i in range(len(arg_types)))
    return (
        _HARNESS.replace("@FIELDS@", fields)
        .replace("@PREPARE@", prepare)
        .replace("@COUNT@", str(len(arg_types)))
        .replace("@RET@", ret_type)
        .replace("@TARGET@", target)
        .replace("@CALL@", call)
        .replace("@FORMAT@", _cs_format(ret_type))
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
        raise TypeError("None arg is only supported on float C# backends")
    if kind == "bool":
        return "true" if item else "false"
    return str(int(item))


def _decode_result(raw: str, kind):
    """Decode one reply. kind is a scalar kind, a list of per-item kinds
    (value tuple), or "array:<kind>"."""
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


def _dotnet_env():
    env = dict(os.environ)
    env.setdefault("DOTNET_CLI_TELEMETRY_OPTOUT", "1")
    env.setdefault("DOTNET_NOLOGO", "1")
    env.setdefault("DOTNET_SKIP_FIRST_TIME_EXPERIENCE", "1")
    env.setdefault("DOTNET_CLI_UI_LANGUAGE", "en")
    return env


class _Harness:
    def __init__(self, dotnet: str, dll: str, log_path: str):
        self.log_path = log_path
        harness_pool.make_room()
        self.log = open(log_path, "w", encoding="utf-8")
        self.proc = subprocess.Popen(
            [dotnet, dll],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=self.log,
            text=True,
            encoding="utf-8",
            bufsize=1,
            env=_dotnet_env(),
        )

    def request(self, lines: list) -> str:
        harness_pool.touch(self)
        if self.proc.poll() is not None:
            raise RuntimeError(f"C# harness exited: {self._tail()}")
        try:
            self.proc.stdin.write("".join(line + "\n" for line in lines))
            self.proc.stdin.flush()
            reply = self.proc.stdout.readline()
        except OSError as e:
            raise RuntimeError(f"C# harness pipe failed: {e}")
        if not reply:
            self.proc.wait()
            raise RuntimeError(f"C# harness exited: {self._tail()}")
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


def cs_values_equal(result, expected) -> bool:
    """Exact match for ints, booleans, and None; allow tiny float noise.

    C# int/long wrap on overflow (unchecked by default) where Python ints do
    not; a wrapped result fails the exact int match, which is the honest
    outcome. Same rules as java_values_equal. Lists (multi-value results)
    compare item by item with the same rule.
    """
    return multivalue.compare(result, expected, _cs_scalar_equal)


def _cs_scalar_equal(result, expected) -> bool:
    if result == expected:
        return True
    if result is None or expected is None:
        return False
    try:
        return math.isclose(float(result), float(expected), rel_tol=0.0, abs_tol=1e-12)
    except (TypeError, ValueError):
        return False


def _target_framework_for(dotnet: str) -> str:
    """net<major>.0 for the newest SDK `dotnet --version` reports."""
    global _target_framework
    if _target_framework:
        return _target_framework
    found = subprocess.run([dotnet, "--version"], capture_output=True, text=True, env=_dotnet_env())
    match = re.match(r"\s*(\d+)\.", found.stdout or "")
    if found.returncode != 0 or match is None:
        raise RuntimeError(
            "C# backend requested, but `dotnet --version` found no SDK: "
            + (found.stderr or found.stdout or "").strip()
        )
    _target_framework = f"net{match.group(1)}.0"
    return _target_framework


def load_cs(source_file: str, function_name: str, arg_count: int):
    """Build once with `dotnet build`, start one .NET process, and return a callable.

    Does not download an SDK or any NuGet package.
    """
    if not source_file:
        raise FileNotFoundError(f"C# source not found: {source_file}")
    resolved = _resolve_path(source_file)
    try:
        ident = _file_ident(resolved)
    except OSError:
        raise FileNotFoundError(f"C# source not found: {source_file}")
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
    target, ret_kind, ret_type, arg_types = parse_cs_signature(text, function_name, arg_count)
    dotnet = find_dotnet()
    if not dotnet:
        raise RuntimeError("C# backend requested, no dotnet on PATH")
    tfm = _target_framework_for(dotnet)
    build_dir = os.path.join(os.getcwd(), "build")
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in function_name) or "fn"
    work_dir = os.path.join(build_dir, f"xylem_cs_{safe}_{digest}_{arg_count}")
    proj_dir = os.path.join(work_dir, "proj")
    out_dir = os.path.join(work_dir, "out")
    os.makedirs(proj_dir, exist_ok=True)
    with open(os.path.join(proj_dir, "XylemSource.cs"), "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(os.path.join(proj_dir, "XylemHarness.cs"), "w", encoding="utf-8") as handle:
        handle.write(_harness_source(target, ret_type, arg_types))
    project = os.path.join(proj_dir, "XylemHarness.csproj")
    with open(project, "w", encoding="utf-8") as handle:
        handle.write(_CSPROJ.replace("@TFM@", tfm))
    command = [dotnet, "build", project, "-c", "Release", "-o", out_dir, "--nologo", "-v", "q"]
    built = subprocess.run(command, capture_output=True, text=True, env=_dotnet_env())
    dll = os.path.join(out_dir, "XylemHarness.dll")
    if built.returncode != 0 or not os.path.isfile(dll):
        raise RuntimeError((built.stdout + "\n" + built.stderr).strip() or "C# build failed")
    log_path = os.path.join(work_dir, f"harness_{os.getpid()}.stderr.log")
    harness = _Harness(dotnet, dll, log_path)
    harness_pool.track(harness, lambda: _evict(live_key, harness))
    arg_kinds = [_CS_TYPES[cs_type] for cs_type in arg_types]

    def wrapper(*args, _harness=harness, _kinds=arg_kinds, _ret=ret_kind):
        if harness_pool.evicted(_harness):
            return call_cs(source_file, function_name, list(args))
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


def call_cs(source_file: str, function_name: str, args: list):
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
    fn = load_cs(source_file, function_name, arg_count)
    return fn(*args)


def time_cs(source_file: str, function_name: str, cases: list):
    """Time calls only. dotnet build, runtime startup, and the pipe are not included.

    Amortized like time_java: one process parses the arguments once, runs one
    full warm-up pass so tiered JIT has promoted the call path, then times
    `loops` passes over all cases with Stopwatch (loops = 300, microseconds
    per call).
    """
    if not cases:
        return None
    arg_count = len(cases[0].get("args") or [])
    load_cs(source_file, function_name, arg_count)
    entry = _loaded[(_resolve_path(source_file), function_name, arg_count)]
    kinds = entry["arg_kinds"]
    lines = []
    for case in cases:
        args = case.get("args") or []
        lines.append("\t".join(_encode_arg(item, kind) for item, kind in zip(args, kinds)))
    loops = 300
    us = entry["harness"].request([f"bench\t{loops}\t{len(lines)}"] + lines)
    return round(float(us), 3)


def find_dotnet():
    """Path to the dotnet CLI, or "". Does not check that an SDK (not just a runtime) is present."""
    global _dotnet_name
    if _dotnet_name:
        return _dotnet_name
    _dotnet_name = shutil.which("dotnet") or None
    return _dotnet_name or ""
