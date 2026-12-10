"""Per-backend build and launch of the bench2 harnesses (xylem/backends/<lang>/bench2_harness.<ext>).

One harness process = one function (fresh process per file, v2 §6), so a JIT only ever sees one call target.

* Compiled backends (C, C++, Rust, Zig, Nim, Go, Java, Kotlin, Dart) get a small generated **glue** that binds the
  harness's `xy_call` to the port function (or to a bench fixture) at compile time, so the call is direct and may be
  inlined, as in v1. C/C++/Rust/Zig build a DLL that `native_host.py` drives; the others build a pipe program.
* Interpreted / JIT-at-load backends (Python, Lua, Ruby, Perl, PHP, JavaScript, TypeScript, Julia) load the port
  file at start-up and look the function up by name. `@identity` / `@light` / `@heavy` select a built-in fixture.

`target(...)` returns an unstarted `driver.PipeTarget`; use it as a context manager. Builds are cached under
build/bench2/<backend>/<hash>/ (build/ is never pushed).

For the chain runner: `body=` replaces the default one-call glue body (compiled backends) and `nout=` sets how many
floats it writes, so a generated chain can be timed by the same harness.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from .driver import TIMING_POOL, PipeTarget

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
BACKENDS_DIR = REPO_ROOT / "xylem" / "backends"
EXAMPLES = REPO_ROOT / "examples"
DEFAULT_BUILD = REPO_ROOT / "build" / "bench2"
HERE = Path(__file__).resolve().parent

EXT = {"python": "py", "c": "c", "rust": "rs", "cpp": "cpp", "zig": "zig", "nim": "nim", "go": "go", "java": "java",
       "kotlin": "kt", "javascript": "js", "typescript": "ts", "julia": "jl", "dart": "dart", "lua": "lua",
       "ruby": "rb", "perl": "pl", "php": "php"}
# The 17 runnable backends on the laptop (C#, F#, Elixir excluded: morning-queue task H).
LAPTOP_BACKENDS = list(EXT)
NATIVE_DLL = {"c", "cpp", "rust", "zig"}
FIXTURE_FN = {"identity": "xylem_bench_identity", "light": "xylem_bench_light", "heavy": "xylem_bench_heavy"}

C_FLAGS = ["-O2"]  # as native_bench / c_caller (_C_OPT)
CPP_FLAGS = ["-O2"]  # cpp_caller _CPP_OPT
RUST_FLAGS = ["-O"]  # rust_caller (opt-level=3)
ZIG_FLAGS = ["-O", "ReleaseFast"]  # zig_caller _ZIG_OPT
NIM_FLAGS = ["-d:release"]  # nim_caller
JULIA_FLAGS = ["--startup-file=no", "--history-file=no", "--color=no", "--banner=no"]
DENO_FLAGS = ["run", "--quiet", "--no-prompt", "--no-remote", "--no-npm", "--no-lock", "--allow-read"]


def harness_path(backend: str) -> Path:
    return BACKENDS_DIR / backend / f"bench2_harness.{EXT[backend]}"


def tool(name: str) -> str:
    p = shutil.which(name)
    if not p:
        raise RuntimeError(f"{name} not on PATH")
    return p


# Runtime each load-at-start backend needs (python runs on sys.executable). Looked up only for the backend being
# started, so a run that never uses Julia (or Lua, Ruby, ...) doesn't need it installed.
LOADER_TOOL = {"lua": "lua", "ruby": "ruby", "perl": "perl", "php": "php", "javascript": "node",
               "typescript": "deno", "julia": "julia"}
LOADER_FLAGS = {"typescript": DENO_FLAGS, "julia": JULIA_FLAGS}


def launcher(backend: str) -> list:
    """Command prefix that starts a load-at-start harness. Raises RuntimeError if that backend's runtime is missing."""
    if backend == "python":
        return [sys.executable, "-I"]
    return [tool(LOADER_TOOL[backend])] + list(LOADER_FLAGS.get(backend, []))


# Toolchain each compiled backend needs to build its harness (first missing one is reported).
BUILD_TOOLS = {"c": ("gcc",), "cpp": ("g++",), "rust": ("rustc",), "zig": ("zig",), "nim": ("nim",), "go": ("go",),
               "java": ("javac", "java"), "kotlin": ("kotlinc", "java"), "dart": ("dart",)}


def missing_runtime(backend: str) -> str | None:
    """None if this machine can run `backend`, else the name of the missing tool (no build, no launch)."""
    if backend == "python":
        return None
    for name in (LOADER_TOOL[backend],) if backend in LOADER_TOOL else BUILD_TOOLS.get(backend, ()):
        if not shutil.which(name):
            return name
    return None


# --------------------------------------------------------------------------------------------------------------
# ports


def _python_stem(job: str) -> str | None:
    for f in sorted((REPO_ROOT / "library").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d.get("job") == job and (d.get("language") or "python") == "python":
            return Path(d["source_file"].replace("\\", "/")).stem
    return None


def port_path(backend: str, job: str) -> str | None:
    stem = _python_stem(job)
    if not stem:
        return None
    if backend == "java":
        stem = "".join(p[:1].upper() + p[1:] for p in stem.split("_"))
    p = EXAMPLES / f"{stem}.{EXT[backend]}"
    return str(p) if p.is_file() else None


def port_function(backend: str, path: str) -> str:
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    m = re.search(r"xylem:function\s+([A-Za-z_]\w*)", text)
    if m:
        return m.group(1)
    if backend == "python":
        m = re.search(r"^def\s+([A-Za-z_]\w*)", text, re.M)
        if m:
            return m.group(1)
    raise RuntimeError(f"no xylem:function header in {path}")


def runtime_version(backend: str) -> str:
    cmds = {"c": ["gcc", "--version"], "cpp": ["g++", "--version"], "rust": ["rustc", "--version"],
            "zig": ["zig", "version"], "nim": ["nim", "--version"], "go": ["go", "version"],
            "java": ["java", "-version"], "kotlin": ["kotlinc", "-version"], "javascript": ["node", "--version"],
            "typescript": ["deno", "--version"], "julia": ["julia", "--version"], "dart": ["dart", "--version"],
            "lua": ["lua", "-v"], "ruby": ["ruby", "-v"], "perl": ["perl", "-e", "print $^V"],
            "php": ["php", "-v"], "python": [sys.executable, "--version"]}
    c = cmds.get(backend)
    if not c:
        return ""
    exe = shutil.which(c[0]) or c[0]
    try:
        r = subprocess.run([exe] + c[1:], capture_output=True, text=True, timeout=120)
        txt = (r.stdout + r.stderr).strip().splitlines()
        return " | ".join(x.strip() for x in txt[:3] if x.strip())[:200]
    except Exception as e:  # noqa: BLE001
        return f"unknown ({e})"


# --------------------------------------------------------------------------------------------------------------
# glue (compiled backends)


def default_body(backend: str, fn: str, arity: int, port: str | None) -> str:
    """One call, scalar result: o[0] = fn(a0, .., a{arity-1})."""
    if backend in ("c", "cpp"):
        args = ", ".join(f"a[{k}]" for k in range(arity))
        return f"o[0] = {fn}({args});"
    if backend in ("rust", "zig"):
        args = ", ".join(f"a[{k}]" for k in range(arity))
        return f"o[0] = {fn}({args});"
    if backend == "nim":
        args = ", ".join(f"a[{k}]" for k in range(arity))
        return f"o[0] = {fn}({args})"
    if backend == "go":
        args = ", ".join(f"d[at+{k}]" for k in range(arity))
        return f"o[0] = {fn}({args})"
    if backend in ("java", "kotlin", "dart"):
        args = ", ".join(f"d[at + {k}]" for k in range(arity))
        if backend == "java":
            owner = Path(port).stem if port else "Bench2Harness"
            return f"o[0] = {owner}.{fn}({args});"
        return f"o[0] = {fn}({args});" if backend == "dart" else f"o[0] = {fn}({args})"
    raise ValueError(backend)


def _glue(backend: str, port_text: str, harness_text: str, body: str, arity: int, nout: int,
          port_abs: str | None, harness_abs: str) -> dict:
    """Return {filename: content} for the build directory."""
    fwd = lambda p: p.replace("\\", "/")  # noqa: E731
    if backend in ("c", "cpp"):
        inc_port = f'#include "{fwd(port_abs)}"\n' if port_abs else ""
        ext = "c" if backend == "c" else "cpp"
        return {f"glue.{ext}": f"/* generated by xylem.bench2.langs */\n#define XY_ARITY {arity}\n#define XY_NOUT {nout}\n"
                               f"{inc_port}#include \"{fwd(harness_abs)}\"\n"
                               f"static inline void xy_call(const double *a, double *o) {{ {body} }}\n"}
    if backend == "rust":
        glue = (f"\n// ---- generated glue (xylem.bench2.langs) ----\nconst XY_ARITY: usize = {arity};\n"
                f"const XY_NOUT: usize = {nout};\n#[inline]\nfn xy_call(a: &[f64], o: &mut [f64]) {{ {body} }}\n")
        return {"lib.rs": port_text + "\n" + harness_text + glue}
    if backend == "zig":
        glue = (f"\n// ---- generated glue (xylem.bench2.langs) ----\nconst XY_ARITY: usize = {arity};\n"
                f"const XY_NOUT: usize = {nout};\ninline fn xy_call(a: [*]const f64, o: *[XY_NOUT]f64) void {{ {body} }}\n")
        return {"main.zig": port_text + "\n" + harness_text + glue}
    if backend == "nim":
        inc_port = 'include "port.nim"\n' if port_abs else ""
        files = {"main.nim": f"# generated by xylem.bench2.langs\nconst XY_ARITY = {arity}\nconst XY_NOUT = {nout}\n"
                             f"{inc_port}include \"bench2_harness.nim\"\n"
                             f"proc xyCall(a: ptr UncheckedArray[float], o: var array[XY_NOUT, float]) {{.inline.}} =\n"
                             f"  {body}\nxyMain()\n",
                 "bench2_harness.nim": harness_text}
        if port_abs:
            files["port.nim"] = port_text
        return files
    if backend == "go":
        files = {"go.mod": "module xybench2\n\ngo 1.21\n", "bench2_harness.go": harness_text,
                 "glue.go": f"package main\n\n// generated by xylem.bench2.langs\nconst xyArity = {arity}\nconst xyNout = {nout}\n\n"
                            f"func xyCall(d []float64, at int, o []float64) {{\n\t{body}\n}}\n"}
        if port_abs:
            files["port.go"] = re.sub(r"^package\s+\w+", "package main", port_text, count=1, flags=re.M)
        return files
    if backend == "java":
        files = {"Bench2Harness.java": harness_text,
                 "XyGlue.java": f"// generated by xylem.bench2.langs\nfinal class XyGlue {{\n    static final int ARITY = {arity};\n"
                                f"    static final int NOUT = {nout};\n"
                                f"    static void call(double[] d, int at, double[] o) {{ {body} }}\n}}\n"}
        if port_abs:
            files[Path(port_abs).name] = port_text
        return files
    if backend == "kotlin":
        files = {"bench2_harness.kt": harness_text,
                 "glue.kt": f"// generated by xylem.bench2.langs\nconst val XY_ARITY = {arity}\nconst val XY_NOUT = {nout}\n"
                            f"@Suppress(\"NOTHING_TO_INLINE\")\ninline fun xyCall(d: DoubleArray, at: Int, o: DoubleArray) {{ {body} }}\n"}
        if port_abs:
            files["port.kt"] = port_text
        return files
    if backend == "dart":
        imp = "import 'port.dart';\n" if port_abs else ""
        files = {"bench2_harness.dart": harness_text,
                 "xy_glue.dart": f"// generated by xylem.bench2.langs\nimport 'dart:typed_data';\n"
                                 f"import 'bench2_harness.dart';\n{imp}"
                                 f"const int xyArity = {arity};\nconst int xyNout = {nout};\n"
                                 f"@pragma('vm:prefer-inline')\n"
                                 f"void xyCall(Float64List d, int at, Float64List o) {{ {body} }}\n"}
        if port_abs:
            files["port.dart"] = port_text
        return files
    raise ValueError(backend)


def _build(backend: str, work: Path, files: dict) -> list:
    """Compile in `work`; return the command that starts the harness."""
    py_host = [sys.executable, "-I", str(HERE / "native_host.py")]
    if backend == "c":
        out = work / "xyb.dll"
        cmd = [tool("gcc")] + C_FLAGS + ["-shared", "-static-libgcc", "-o", str(out), str(work / "glue.c")]
        _run(cmd, work)
        return py_host + [str(out)]
    if backend == "cpp":
        out = work / "xyb.dll"
        cmd = [tool("g++")] + CPP_FLAGS + ["-shared", "-static-libgcc", "-static-libstdc++", "-o", str(out),
                                           str(work / "glue.cpp")]
        _run(cmd, work)
        return py_host + [str(out)]
    if backend == "rust":
        out = work / "xyb.dll"
        _run([tool("rustc")] + RUST_FLAGS + ["--crate-type", "cdylib", "--crate-name", "xyb", "-o", str(out),
                                             str(work / "lib.rs")], work)
        return py_host + [str(out)]
    if backend == "zig":
        out = work / "xyb.dll"
        libc = [] if os.name == "nt" else ["-lc"]
        _run([tool("zig"), "build-lib", "-dynamic"] + ZIG_FLAGS + ["--cache-dir", str(work / "zig-cache"),
                                                                  f"-femit-bin={out}"] + libc + [str(work / "main.zig")], work)
        return py_host + [str(out)]
    if backend == "nim":
        out = work / "xyb.exe"
        _run([tool("nim"), "c"] + NIM_FLAGS + ["--hints:off", "--colors:off", "--skipParentCfg",
                                               "--nimcache:" + str(work / "nimcache"), "--out:" + str(out),
                                               str(work / "main.nim")], work)
        return [str(out)]
    if backend == "go":
        out = work / "xyb.exe"
        _run([tool("go"), "build", "-trimpath", "-o", str(out), "."], work)
        return [str(out)]
    if backend == "java":
        cls = work / "classes"
        cls.mkdir(exist_ok=True)
        srcs = [str(work / f) for f in files if f.endswith(".java")]
        _run([tool("javac"), "-encoding", "UTF-8", "-nowarn", "-d", str(cls)] + srcs, work)
        return [tool("java"), "-Dfile.encoding=UTF-8", "-cp", str(cls), "Bench2Harness"]
    if backend == "kotlin":
        jar = work / "xyb.jar"
        srcs = [str(work / f) for f in files if f.endswith(".kt")]
        _run([tool("kotlinc")] + srcs + ["-nowarn", "-include-runtime", "-d", str(jar)], work)
        return [tool("java"), "-cp", str(jar), "Bench2Harness"]
    if backend == "dart":
        return [tool("dart"), "--suppress-analytics", "run", str(work / "bench2_harness.dart")]
    raise ValueError(backend)


def _run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"build failed ({' '.join(map(str, cmd[:3]))} ...):\n{(r.stderr or r.stdout)[-3000:]}")


# --------------------------------------------------------------------------------------------------------------


HARNESS_FILE = {"nim": "bench2_harness.nim", "go": "bench2_harness.go", "java": "Bench2Harness.java",
                "kotlin": "bench2_harness.kt", "dart": "bench2_harness.dart"}


def target(backend: str, port: str | None = None, fn: str | None = None, arity: int = 1, fixture: str | None = None,
           body: str | None = None, nout: int = 1, build_dir=None, sources: dict | None = None,
           harness: str | None = None, pool: str = TIMING_POOL, timeout_s: float | None = None) -> PipeTarget:
    """An unstarted PipeTarget for one function (port+fn) or one bench fixture ("identity" | "light" | "heavy").

    pool: driver.TIMING_POOL (default; serial, pinned) or driver.CORRECTNESS_POOL (untimed checks, unpinned).
    timeout_s: the harness reply timeout (callers pass driver.Config.timeout_s); None keeps PipeTarget's default.

    sources: generated build files supplied whole by a caller (the chain generators), instead of port + default glue.
      Compiled backends use the same file names as the default glue (glue.c, glue.cpp, lib.rs, main.zig, main.nim,
      glue.go + any .go, XyGlue.java + any .java, glue.kt + any .kt, xy_glue.dart + any .dart). In their text,
      @@XY_HARNESS_PATH@@ becomes the harness path (C/C++ #include) and @@XY_HARNESS_TEXT@@ the harness source
      (Rust/Zig single file); Nim/Go/Java/Kotlin/Dart get the harness file added under its usual name.
      Load-at-start backends: {module file name: text}; the first file is loaded and `fn` is called.
    harness: an alternate harness file (e.g. a sabotage fixture); default xylem/backends/<lang>/bench2_harness.<ext>.
    """
    if sources is None and (port is None) == (fixture is None) and body is None:
        raise ValueError("give exactly one of port or fixture (or a custom body, or sources)")
    harness = Path(harness) if harness else harness_path(backend)
    if not harness.is_file():
        raise RuntimeError(f"no bench2 harness for {backend}: {harness}")
    build_dir = Path(build_dir or DEFAULT_BUILD)
    label = f"{backend}:{fixture or fn or 'sources'}"
    tkw = {} if timeout_s is None else {"timeout_s": float(timeout_s)}

    if backend not in NATIVE_DLL | {"nim", "go", "java", "kotlin", "dart"}:  # load-at-start backends
        if sources:
            key = hashlib.sha256(json.dumps([backend, sources], sort_keys=True).encode()).hexdigest()[:16]
            mod_dir = build_dir / backend / ("src_" + key)
            mod_dir.mkdir(parents=True, exist_ok=True)
            for name, text in sources.items():
                (mod_dir / name).write_text(text, encoding="utf-8", newline="\n")
            port = str(mod_dir / next(iter(sources)))
        sel = f"@{fixture}" if fixture else str(Path(port).resolve())
        fname = FIXTURE_FN[fixture] if fixture else fn
        base = launcher(backend)
        logs = build_dir / backend
        logs.mkdir(parents=True, exist_ok=True)
        return PipeTarget(backend, base + [str(harness), sel, fname, str(arity)], label=label,
                          log_path=str(logs / "harness.stderr.log"), pool=pool, **tkw)

    fname = FIXTURE_FN[fixture] if fixture else fn
    port_text = Path(port).read_text(encoding="utf-8") if port else ""
    harness_text = harness.read_text(encoding="utf-8")
    if sources is not None:
        hp = str(harness).replace("\\", "/")
        files = {name: text.replace("@@XY_HARNESS_PATH@@", hp).replace("@@XY_HARNESS_TEXT@@", harness_text)
                 for name, text in sources.items()}
        if backend in HARNESS_FILE:
            files[HARNESS_FILE[backend]] = harness_text
    else:
        body = body or default_body(backend, fname, arity, port)
        files = _glue(backend, port_text, harness_text, body, arity, nout,
                      str(Path(port).resolve()) if port else None, str(harness))
    key = hashlib.sha256(json.dumps([backend, files, port_text, harness_text], sort_keys=True).encode()).hexdigest()[:16]
    work = build_dir / backend / key
    stamp = work / "built.json"
    if stamp.is_file():
        cmd = json.loads(stamp.read_text(encoding="utf-8"))
    else:
        work.mkdir(parents=True, exist_ok=True)
        for name, text in files.items():
            (work / name).write_text(text, encoding="utf-8", newline="\n")
        cmd = _build(backend, work, files)
        stamp.write_text(json.dumps(cmd), encoding="utf-8")
    return PipeTarget(backend, cmd, cwd=str(work), label=label, log_path=str(work / "harness.stderr.log"), pool=pool,
                      **tkw)
