# Backend Adapter Spec

Design document. Nothing here is built yet. This is the contract for the refactor that turns the language if-chain in `xylem/cli.py` into a registry of backends.

Status: proposal, 2026-12-05. Describes the code at `f5529c0` plus the Go and Zig callers (`xylem/hasher/go_caller.py`, `xylem/hasher/zig_caller.py`) from the same day.

## 1. Purpose

Xylem's claim is that a job (`xylem:math.clamp`) is a contract and a function in any language is one backend for it. A backend counts when it passes the same cases file as every other backend for that job. That is the cross-language check, and it is what lets `bench` pick the fastest backend honestly. Today every language is wired into the core by hand. `hash_dir` has one ~70-line branch per extension, `call_hash` and `bench_job` know only C and Rust, `time_chains.py` reaches into private helpers of each caller, and `languages.py` keeps its own table. Adding a language means touching four places. That is why Go and Zig stood as "not implemented yet" stubs for so long, and why they still can't be reached through `call` or `bench`. A fixed adapter interface plus a registry turns adding a language into dropping one folder into `xylem/backends/<lang>/`. Core code stays untouched, every command picks the language up at once, and one shared test suite proves the new backend agrees with the others.

The refactor is a **lift-and-shift**. Every rule below describes what the current callers already do. Where they disagree, this doc says so and picks the behavior that keeps existing results identical.

## 2. The interface

### 2.1 Protocol

```python
# xylem/backends/__init__.py
from typing import Any, Callable, Optional, Protocol, Sequence


class BackendError(RuntimeError):
    """Base for backend failures. Subclasses RuntimeError so existing `except RuntimeError` keeps working."""

class ToolchainMissing(BackendError):
    """The compiler/runtime is not on PATH. Never install one."""

class BuildFailed(BackendError):
    """The toolchain ran and rejected the source. Message = compiler stderr (stripped)."""

class SignatureError(BackendError):
    """The source does not declare the function, or uses an unsupported type, or arity mismatches."""


class Loaded(Protocol):
    """What load() returns. One per (resolved source, function, arg_count)."""
    language: str
    source_file: str          # as given (not resolved), for messages and library entries
    function_name: str
    arg_count: int
    ret_kind: str             # "int" | "int64" | "float" | "double" | "bool" | "optional_bool" | backend-specific
    arg_kinds: tuple[str, ...]

    def __call__(self, *args) -> Any: ...            # encode -> native call -> decode
    raw: Optional[Callable]                           # native callable taking pre-encoded args, or None
    def encode(self, args: Sequence) -> list: ...     # Python values -> what raw() takes


class BackendAdapter(Protocol):
    language: str                          # "python", "c", "rust", "go", "zig"
    source_extensions: tuple[str, ...]     # (".c", ".h"); first entry is the one hash_dir scans for
    tools: tuple[str, ...]                 # names probed on PATH, in order: ("gcc", "clang")
    implemented: bool                      # False = known language, no loader yet (scaffold output)
    record_mode: str                       # "content" (Python: normalize + content hash)
                                           # "external" (everything else: record-external, verified_external)

    def find_toolchain(self) -> Optional[str]: ...
    def admit_source(self, path: str) -> Optional[dict]: ...
    def load(self, path: str, function: str, arg_count: int) -> Loaded: ...
    def call(self, loaded: Loaded, args: Sequence) -> Any: ...
    def time(self, loaded: Loaded, cases: list[dict], iterations: int = 300) -> Optional[float]: ...
    def values_equal(self, a: Any, b: Any) -> bool: ...

    # Defaulted in BaseBackend; override only if the language differs.
    def cases_path(self, path: str) -> str: ...
```

The task brief sketched `load(self, path, job, function)`. The spec uses `load(path, function, arg_count)` instead, because that is what every current caller takes (`load_c`, `load_rust`, `load_go`, `load_zig`). The job is not needed to build or call anything. It comes from `admit_source` and goes to the library. `arg_count` *is* needed: C and Go/Zig check it against the declared signature, and Rust and C pick ctypes `argtypes` from it.

### 2.2 Method contracts

**`find_toolchain() -> Optional[str]`**
- Returns the tool name that will be invoked (`"gcc"`, `"rustc"`, `"go"`, `"zig"`, `"python"`), or `None` when nothing in `tools` works.
- It probes by running `<tool> --version` (or `version` for go/zig). A non-zero exit counts as missing.
- It caches a positive result for the life of the process, as `_gcc_name` / `_rustc_name` / `_go_name` / `_zig_name` do now. A negative result is not cached, so a user who fixes PATH mid-session is not penalized.
- It never downloads or installs anything (ADDING_A_LANGUAGE.md step 2).
- Current callers return `""` for missing. The adapter returns `None`, and the shim (section 5) maps that back to `""` for old imports.

**`admit_source(path) -> Optional[dict]`**
- It reads the header markers from the file **without compiling or running it** ("do not run an unknown file to discover the language").
- It returns `{"job": str, "function": str, "cases": str, "markers": dict}` when the file declares both `xylem:job` and `xylem:function`. `cases` is `cases_path(path)` whether or not that file exists. `markers` holds any other `// xylem:<key> <value>` lines (for example `{"returns": "optional_bool", "signature": "double(double, double)"}`).
- It returns `None` when either marker is missing. `hash_dir` turns `None` into `"<name> Refused. No xylem:job or xylem:function."`, counted as both failed and refused, exactly as today.
- Marker syntax is the comment form for the language: `// xylem:job ...` for C, Rust, Go and Zig. Python has no header markers today, because job/category/intent come from the CLI flags and `guess_category`. The Python adapter therefore returns `{"job": "", "function": parse_file(path)["function_name"], ...}`, or `None` if `parse_file` fails.
- This is **not** the same as today's `languages.admit_source(path)`, which answers whether a loader and tool exist for this extension. That question moves to the registry as `registry.admit(path)` (section 3.3), and `report` / `verify-examples` keep calling it under the old name through the shim.

**`load(path, function, arg_count) -> Loaded`**
- Build once, cache, and return a handle. Build output goes under `<cwd>/build/` and nowhere else.
- Cache key: `(abspath(path), function, arg_count)`. Validity: `(st_mtime_ns, st_size)` of the source, then a content digest. If mtime changed but the digest didn't, reuse the build (C/Go/Zig do this today). The digest covers the source bytes plus any build-mode tag that changes output (C `-O2`, Rust `O`, Zig `ReleaseFast`, Go harness version), so a stale build at another opt level is never reused.
- On Windows a prior DLL or exe may be locked. On a failed build, retry once into a `_<pid>`-suffixed path, and raise only if that also fails. All four compiled callers do this.
- Errors:
  - `FileNotFoundError` if the path is empty, missing or not a regular file. The message is `"<Language> source not found: <path>"`.
  - `ToolchainMissing` if `find_toolchain()` is `None`. The message is `"<Language> backend requested, no <tool> on PATH"`, the same wording as today.
  - `SignatureError` for a missing function, an unsupported type or an arity mismatch.
  - `BuildFailed` with the compiler stderr, or stdout, or `"<Language> compile failed"`.
- Signature detection stays **per backend** (see the tensions in section 7). The handle records the result as `ret_kind` / `arg_kinds`.
- `load` must not call the function.

**`call(loaded, args) -> Any`**
- It encodes the Python args, calls once and decodes. The result is a plain Python value: `int`, `float`, `bool` or `None`.
- Shared decoding rules, which every compiled backend applies today:
  - A NaN float result becomes `None`.
  - An integral float with `abs < 2**53` becomes `int`, so `2.0` compares equal to an expected `2` and prints as `2`.
  - With `optional_bool`, the native int maps 1 → `True`, 0 → `False`, -1 → `None`, and any other value raises `BackendError`.
  - `None` as an **argument** becomes NaN on float parameters and raises `TypeError` on int parameters.
- The function's own stdout must not mix into the result. ctypes backends get this for free. The Go harness redirects `os.Stdout`.
- `call` must re-check the source's `(mtime, size)` and reload if it changed. Today that's the `_call_cache` fast path in `call_c`, `call_rust`, `call_go` and `call_zig`.

**`time(loaded, cases, iterations=300) -> Optional[float]`**
- Returns mean **microseconds per call**, rounded to 3 decimals, or `None` for an empty case list.
- Timing convention, which every caller follows today:
  1. Encode every case's args once, before timing.
  2. Warm up by calling each case once.
  3. Time `iterations` passes over all cases with `time.perf_counter()`, or the language's own monotonic clock when timing runs out of process.
  4. Divide by `iterations * len(cases)`.
- Compile, process start and encode/decode are **excluded**. `bench` prints "C time excludes compile." and the same holds for every backend.
- Out-of-process backends (Go) must run the loop on their side of the pipe and return the figure. Timing a pipe round-trip would compare process I/O against ctypes calls.
- `time` must not check results. `bench` only times backends that are already verified.

**`values_equal(a, b) -> bool`**
- The comparison `hash_dir` and `call` use between a backend result and a case `expect`.
- The current rule, shared by `c_values_equal`, `rust_values_equal` (which lives in cli.py) and the Go/Zig versions: `a == b` → True; else if either is `None` → False; else `math.isclose(float(a), float(b), rel_tol=0, abs_tol=1e-12)`, and any `TypeError`/`ValueError` → False.
- A backend may override this only to be **stricter**, never looser. A backend doesn't get a weaker case set (ADDING_A_LANGUAGE.md step 4). `BaseBackend` provides the shared rule.

**`cases_path(path) -> str`** (defaulted)
- Compiled languages: `path + ".cases.json"` (`clamp.c.cases.json`).
- Python overrides this with `splitext(path)[0] + ".cases.json"` (`clamp.cases.json`), which is the existing difference and stays as it is.

### 2.3 `Loaded.raw` and `encode`

`time_chains.py`'s raw path and `time_c`/`time_rust` all want the native callable with pre-encoded arguments, so encode/decode cost stays out of the measurement. Today time_chains gets this by calling `c_caller.c_raw_parts`, `rust_caller.load_rust` (which returns `(fn, kind)`) and the private `_encode_arg`/`_decode_result`. The handle exposes the same thing publicly:
- **ctypes backends:** `raw` is the `ctypes` function and `encode(args)` returns the list `raw` takes. To get a result from a raw call, a caller decodes with `loaded(*args)` semantics, or uses `loaded.decode(raw_result)` if time_chains needs it (an optional method).
- **Out-of-process backends (Go):** `raw` is `None`. Callers must fall back to `loaded(*args)` and say so, for example time_chains prints `raw: n/a (out-of-process)`.
- **Python:** `raw` is the imported function and `encode` is identity.

## 3. Registry

### 3.1 Layout

```
xylem/backends/
    __init__.py        # Protocol, errors, BaseBackend, registry
    _common.py         # shared helpers lifted from the callers (section 5.2)
    python/__init__.py # BACKEND = PythonBackend()
    c/__init__.py      # BACKEND = CBackend()
    rust/__init__.py
    go/__init__.py     # go/harness.py for the Go template if it grows
    zig/__init__.py
```

Each `xylem/backends/<lang>/__init__.py` must define a module-level `BACKEND` that satisfies `BackendAdapter`. Nothing else is required. A backend may split itself into more modules inside its folder.

### 3.2 Discovery

The registry scans the package with `pkgutil.iter_modules(xylem.backends.__path__)`. It does not use entry points. The package scan is simple, works from a source checkout and from an installed wheel, and lets the scaffold command add a language without editing any list. Third-party entry points (`xylem.backends` group) can be added later as a second source without changing the contract.

```python
def load_registry() -> "Registry":
    found = {}
    for info in pkgutil.iter_modules(__path__):
        if not info.ispkg or info.name.startswith("_"):
            continue
        module = importlib.import_module(f"{__name__}.{info.name}")
        backend = getattr(module, "BACKEND", None)
        if backend is None:
            raise BackendError(f"xylem/backends/{info.name} has no BACKEND")
        if backend.language in found:
            raise BackendError(f"duplicate backend language {backend.language}")
        found[backend.language] = backend
    return Registry(found)
```

The rules:
- **Import errors are loud.** A backend that fails to import stops the CLI with the traceback. A silent skip would hide a whole language.
- **Importing a backend must be cheap and side-effect free.** No toolchain probes, no compiles, no `build/` directory. `find_toolchain()` runs lazily.
- **Extension conflicts are an error at registry build time**, for example two backends both claiming `.h`. Matching is case-insensitive and goes by the longest suffix, so a future `.cases.json`-like compound extension wins over `.json`.
- **Order** is the alphabetical package scan. Nothing user-visible depends on registry order except `languages` output, which sorts with `python` first, then alphabetically (`python`, `c`, `go`, `rust`, `zig`). The current output order is python, c, rust, go. The new order is a cosmetic change and is called out in the migration PR.

### 3.3 Lookup

```python
class Registry:
    def for_path(self, path) -> Optional[BackendAdapter]      # by extension
    def for_language(self, name) -> Optional[BackendAdapter]  # by "c", "rust", ... (case-insensitive)
    def all(self) -> list[BackendAdapter]
    def admit(self, path) -> dict                              # replaces languages.admit_source
    def describe(self) -> list[str]                            # replaces languages.describe_languages
```

`admit(path)` keeps today's return shape exactly, because `report` and `verify-examples` branch on it:

| case | returns |
|---|---|
| no backend for the extension | `{"ok": False, "reason": "unknown language, no loader"}` |
| backend with `implemented=False` | `{"ok": False, "language": L, "reason": "known language, no loader yet"}` |
| implemented, `find_toolchain()` is None | `{"ok": False, "language": L, "reason": "loader exists, tool missing"}` |
| implemented, tool found | `{"ok": True, "language": L, "tool": T}` |

`describe()` emits the same four states as today: `callable via <tool>`, `loader exists, tool missing`, `<tool> found, no loader yet`, `no loader, tool missing`. `describe` probes with `shutil.which` (as `languages.tool_on_path` does now), not by running the tool, so `languages` stays fast.

### 3.4 `hash_dir` with a registry

The extension branches collapse into one loop. The Python branch stays special, because `record_mode == "content"` runs the `report` → `run_basic_tests` → `hash-function` pipeline, not record-external.

```python
for name in sorted(os.listdir(folder)):
    path = os.path.join(folder, name)
    if not os.path.isfile(path) or name.endswith(".cases.json"):
        continue
    backend = registry.for_path(path)
    if backend is None:
        print(f"{name} Refused. Not Python.")          # existing wording; consider "No loader for this extension."
        failed += 1; refused += 1; continue
    if backend.record_mode == "content":
        ...existing Python pipeline, unchanged...
        continue
    header = backend.admit_source(path)
    if header is None:
        print(f"{name} Refused. No xylem:job or xylem:function.")
        failed += 1; refused += 1; continue
    if not os.path.isfile(header["cases"]):
        skipped += 1; continue
    if not backend.implemented:
        print(f"{name} {backend.language.title()} loader not implemented yet.")
        failed += 1; refused += 1; continue
    if backend.find_toolchain() is None:
        print(f"{name} Refused. {backend.tools[0]} is not on PATH.")
        failed += 1; refused += 1; continue
    ok, reason = run_cases(backend, path, header)        # load + call each case + values_equal
    if not ok:
        shelve_or_report(backend, path, header, reason)  # see 7.4
        failed += 1; continue
    if library_has(backend.language, header["job"], header["function"]):
        print(f"{name} MATCH. Already recorded as {short_id}.")
        skipped += 1; continue
    record_external(path, header, backend.language)     # same subprocess as today
    hashed += 1
```

Three properties to keep:
- The order of checks: header, then cases file, then toolchain, then build.
- The `failed` / `refused` / `skipped` / `hashed` counts.
- Exit code 1 when anything was refused.

The ordering means a file with no cases is a skip, not a refusal, even when the toolchain is missing. That's how it works today.

`call_hash` and `bench_job` get the same treatment. Any `verified_external` entry whose language has an implemented backend with a toolchain becomes callable and benchable. That gives Go and Zig `call`/`bench` with no extra code.

### 3.5 Missing toolchain, everywhere

| command | behavior |
|---|---|
| `languages` | `loader exists, tool missing` |
| `hash-dir` | `<file> Refused. <tool> is not on PATH.`; counted failed + refused; exit 1 |
| `call` | `ToolchainMissing` → `Call failed: <Language> backend requested, no <tool> on PATH`; exit 1 |
| `bench` | the backend is listed with `tool missing` instead of a time, and is never the winner (today an un-timed backend scores 10**12) |
| `verify-examples` / `report` | `HOLD ... loader exists, tool missing` via `registry.admit` |

Nothing anywhere offers to install a toolchain.

## 4. `xylem backend scaffold <language>`

The CLI form is `python -m xylem.cli backend scaffold <language> --ext .x [--ext .y] --tool <name> [--tool <alt>] [--comment "//"]`.

What it does:
1. It validates `<language>`. It must be lowercase `[a-z][a-z0-9_]*`, and it is refused if a backend with that language already exists in the registry or `xylem/backends/<language>/` exists. It refuses if any `--ext` is already claimed. It never overwrites.
2. It writes exactly one file, `xylem/backends/<language>/__init__.py`:

```python
"""<Language> backend. Scaffolded <date>; not implemented."""
from xylem.backends import BaseBackend, ToolchainMissing

class <Language>Backend(BaseBackend):
    language = "<language>"
    source_extensions = (<exts>,)
    tools = (<tools>,)
    implemented = False          # flip to True when load/call/time pass the shared tests
    record_mode = "external"
    comment = "<comment>"        # used by BaseBackend.admit_source for xylem:job / xylem:function

    def load(self, path, function, arg_count):
        raise NotImplementedError("<language> load: compile or start `path`, return a Loaded handle")

    def call(self, loaded, args):
        raise NotImplementedError

    def time(self, loaded, cases, iterations=300):
        raise NotImplementedError

BACKEND = <Language>Backend()
```

   `BaseBackend` already supplies `find_toolchain` (probing `tools` with `--version`), `admit_source` (marker parsing with `comment`), `values_equal`, `cases_path` and `describe`. A scaffolded backend is therefore valid as soon as it's written. `languages` shows `<tool> found, no loader yet` or `no loader, tool missing`, and `hash-dir` refuses its files with `"<Language> loader not implemented yet."`, which is exactly what the Go and Zig stubs did by hand.

3. It prints the next steps: implement `load`/`call`/`time`, add one example plus a `.cases.json` taken from an existing job, run `pytest tests/backends -k <language>`, then flip `implemented = True`. It points to ADDING_A_LANGUAGE.md, which gets updated to describe this flow in the migration.

What it does not do: create examples, edit any other file, compile anything, or touch `library/`.

## 5. Migration plan

There are four PRs. After each one, the `hash-dir examples/` summary and the `library/` contents must be identical to before on a machine with gcc, rustc, go and zig (section 6.4).

### PR 1: add `xylem/backends/` as thin adapters (no moves, no behavior change)
- `xylem/backends/__init__.py`: errors, `Loaded`, `BackendAdapter`, `BaseBackend`, `Registry`, `load_registry()`.
- `xylem/backends/<lang>/__init__.py` for python, c, rust, go and zig. Each **wraps** the existing module:
  - **C:** `load` → `c_caller.load_c` plus `c_raw_parts` for `raw`, `ret_kind` and `arg_kinds`. `call` → `call_c`. `time` → `time_c`. `values_equal` → `c_values_equal`.
  - **Rust:** `load` → `rust_caller.load_rust`, whose `(fn, kind)` return is wrapped into a `Loaded`. The wrapper comes from `rust_caller._call_cache`, or better from a new `rust_raw_parts` added in this PR. `time` → `time_rust`. `values_equal` uses the shared rule. Today `rust_values_equal` lives in `cli.py` and is identical to it.
  - **Go:** wraps `go_caller.load_go`/`call_go`/`time_go`/`go_values_equal`, with `raw = None`.
  - **Zig:** wraps `zig_caller.*`, with `raw` taken from `zig_caller._loaded[...]["raw_fn"]`.
  - **Python:** `load` → `cli.load_entry_function` (moved to `backends/python` in PR 3). `time` → the loop from `cli.time_cases`. `cases_path` is overridden. `record_mode = "content"`.
- `tests/backends/` gets the contract tests (section 6.1). Nothing calls the registry yet.

### PR 2: switch the core to the registry
- `cli.hash_dir`: the five extension branches inside `if not name.endswith(".py"):` (Zig, Go, Rust, C, and the "Not Python" fallthrough) become the single loop in section 3.4. The Python branch body is kept verbatim.
- `cli.call_hash`: the C and Rust `verified_external` blocks become one block (`registry.for_language(entry["language"])`). The `expected_for_c`/`expected_for_rs` duplicates become one `expected_for_external(backend, source, args)` using `backend.cases_path`.
- `cli.bench_job`: the language branches become `backend.time(backend.load(...), cases)`.
- `cli` `record-external` messages: "<Language> can be called if <tool> is on PATH." for any implemented backend.
- `languages.py`: `LANGUAGES`, `describe_languages` and `admit_source` are re-implemented over the registry, and the module keeps its public names.
- `time_chains.py`: `_make_wrapper_caller` and `_make_raw_caller` use `registry.for_language(...)` and `Loaded.raw`/`encode` instead of `c_caller._encode_arg` and similar. `_languages_for` accepts any registered language, not only python/rust/c/mixed.

### PR 3: move the code
| from | to |
|---|---|
| `xylem/hasher/c_caller.py` | `xylem/backends/c/__init__.py` (+ `c/signature.py` if wanted) |
| `xylem/hasher/rust_caller.py` | `xylem/backends/rust/__init__.py` |
| `xylem/hasher/go_caller.py` | `xylem/backends/go/__init__.py` (+ `go/harness.py` for the template) |
| `xylem/hasher/zig_caller.py` | `xylem/backends/zig/__init__.py` |
| `cli.load_entry_function`, `cli.time_cases`, `cli.expected_for` | `xylem/backends/python/__init__.py` |
| `cli.rust_values_equal`, `cli.expected_for_rs`, `cli.expected_for_c` | deleted (replaced by `BaseBackend` methods) |
| duplicated helpers: `_resolve_path`, `_file_ident`, `_cached_source` (and the timing loop) | `xylem/backends/_common.py` |
| `// xylem:job` / `// xylem:function` parsing, written out 4× in `hash_dir` | `BaseBackend.admit_source` |

`xylem/hasher/c_caller.py`, `rust_caller.py`, `go_caller.py` and `zig_caller.py` stay behind as **shims**. Each re-exports the old names (`load_c`, `call_c`, `time_c`, `find_gcc`, `c_values_equal`, `c_raw_parts`, `_encode_arg`, `_decode_result`, and the same for the others), with `find_*` mapping `None` → `""`, so any outside script keeps working. `parser.py`, `normalizer.py`, `tester.py`, `library.py` and `categorize.py` stay in `xylem/hasher/`. They are the hashing engine, not language backends.

### PR 4: remove the shims and add `backend scaffold`
- Remove the shims once nothing in the repo imports them (`grep -r "hasher\.\(c\|rust\|go\|zig\)_caller"` returns nothing).
- Add the `backend scaffold` command (section 4) and rewrite ADDING_A_LANGUAGE.md steps 1 and 3 around it.

## 6. Testing strategy

There is no `tests/` directory today, so the refactor adds one with `pytest`. Every test that needs a toolchain is skipped when `find_toolchain()` is `None`, so the laptop (Python only) runs the Python and contract tests and a fully tooled machine runs everything.

### 6.1 Contract tests (every registered backend, toolchain not required)
- `BACKEND` satisfies the protocol: attributes present and every `source_extensions` entry starts with `.`.
- Importing the backend runs no subprocess and creates no `build/`. Enforced by monkeypatching `subprocess.run`/`Popen` to raise during import.
- `admit_source`: a fixture with both markers returns the dict, a fixture missing either returns `None`, extra markers land in `markers`, and the file is not executed.
- `load("")` and `load("missing.x")` raise `FileNotFoundError`.
- With `find_toolchain` monkeypatched to `None`, `load` raises `ToolchainMissing` (and therefore `RuntimeError`) with the "no <tool> on PATH" wording.
- Shared `values_equal` table: `(1, 1)`, `(None, None)`, `(0.1+0.2, 0.3)`, `(None, 0)`, `(True, True)`, `(1.0, 1)` and `(0.0, 1e-11)` (→ False) must give the same answers on every backend. An override that is looser fails.
- `registry.admit` returns the four exact shapes in section 3.3.

### 6.2 Golden fixtures per backend (toolchain required)
`tests/backends/fixtures/<lang>/` holds the same four jobs in every language, each with its cases copied from the existing Python or Rust example. The `.cases.json` files are shared: the same file for every language.
- `add` (int, int → int): the plain int path.
- `lerp` (double × 3 → double): float args, and integral results coming back as `int`.
- `approx_equal` (`optional_bool`): tri-state and `NaN`/`Infinity` arguments.
- `safe_div` or similar returning NaN → `None`: the None-on-NaN rule.

For each one, `call` must satisfy `values_equal(result, expect)` for every case. `time` must return a float greater than 0 with 3-decimal rounding. A second `load` after `touch` with unchanged content must not rebuild, and a content change must rebuild (asserted by build-dir mtimes or a monkeypatched `subprocess.run` counter).

### 6.3 Cross-backend parity (the real point)
- For every job in `examples/` that has two or more backends, `tests/backends/test_parity.py`:
  - loads every backend whose toolchain is present
  - runs that job's cases through each
  - asserts each result `values_equal` the expectation
  - asserts the backends agree **with each other** pairwise
- The pairwise check catches cases where a case file is too loose to tell two backends apart.
- Parity is checked on results, not on source hashes. Content hashes are only defined for Python (normalized source). Compiled backends are `verified_external` records.
- The parity suite is the gate for `implemented = True`. A new backend must pass the same cases with no weaker set (ADDING_A_LANGUAGE.md step 4).

### 6.4 Refactor safety net (run by Grokbot per PR)
- Before PR 1, on the fully tooled machine, capture the outputs of:
  - `python -m xylem.cli hash-dir examples/` (stdout, counts, exit code)
  - `languages`
  - `verify-examples`
  - `bench` for a few jobs (shape only, not timings)
  - a listing of `library/*.json` (content hashes, short IDs, statuses)
- After each PR, rerun and diff. The expected diff is empty, except the `languages` ordering in PR 2 and any wording change a PR calls out.
- No Python content hash may change. ADDING_A_LANGUAGE.md step 6 says "do not rehash the catalog", and the adapters never touch `normalize`.
- `library/` side effects from the verification run are not pushed (CHAKI_CONTEXT policy).

## 7. Tensions found in the current callers

These are the differences between `c_caller.py`, `rust_caller.py`, `go_caller.py`, `zig_caller.py` and the Python path that the interface has to absorb. The lift-and-shift keeps each one's behavior and lets the adapter hide the difference.

1. **`load` return shape.** `load_c`, `load_go` and `load_zig` return a wrapper callable. `load_rust` returns `(raw ctypes fn, kind)`, and its wrapper is only reachable through `_call_cache`. **Flattened** into `Loaded` (callable, plus `raw`, `encode`, `ret_kind` and `arg_kinds`).
2. **Signature detection is different per language, and stays that way.**
   - C: an optional `// xylem:signature ret(args)` marker, defaulting to all `int`.
   - Rust: a text heuristic. Any `f64`/`f32` anywhere in the file means float args and return. `-> bool` means bool. The marker means optional_bool.
   - Go and Zig: parse the declaration.
   - Unifying these would change which C/Rust files load and how. That's a semantic change, so it's out of scope. The spec only fixes the output (`ret_kind`/`arg_kinds`), and a later task can move Rust to declaration parsing behind the parity suite.
3. **Kind vocabularies differ.** C uses `int`/`double`/`optional_bool`. Rust uses `int`/`float`/`bool`/`optional_bool`. Zig adds `int64`/`isize`/`float` (f32). Go reports `int`/`float`/`bool` at protocol level. `ret_kind`/`arg_kinds` are informative strings for each backend. Callers must not branch on them except through `raw`/`encode`.
4. **Failed cases in `hash_dir`.** Every backend shelves. When a file's cases fail (bad or empty cases list, load error, call error, or a mismatch), `hash_dir` copies the source and its cases into `library/_untested/` as `<short><ext>` and `<short><ext>.cases.json`, where `<short>` is the first 16 hex of the raw source's content hash, and prints "<name> Untested. Saved to shelf." Python (`<short>.py` / `<short>.cases.json`, hash of the normalized code) and C already did this. The standard flow (Rust, Go, Zig and the rest) now does it too and still prints "<name> <Lang> cases failed." first. Chasen decided this on 2026-12-06. The refactor never added the `shelve_failures` flag planned here: C's shelving lived in its `hash_dir_flow = "c"` path, so the change went into `cli._hash_dir_external_file` rather than the registry. Missing toolchains are still refusals, and a missing cases file is still a skip. Neither is shelved.
5. **Where values_equal lives.** `c_values_equal` is in `c_caller.py`. `rust_values_equal` is in `cli.py`. Go and Zig have their own copies. All four are the same rule, which becomes `BaseBackend.values_equal`.
6. **Digest length and naming.** C uses an 8-hex digest. Rust/Go/Zig use 16. Rust's DLL name has **no** digest (`xylem_rs_<fn>_O.dll`), so a changed source overwrites the same file and depends on the pid fallback when it's locked. PR 3 can move Rust to a digest-named DLL, which only affects `build/`, not results, and note it.
7. **Toolchain probe vs. PATH check.** `find_*` runs the tool, while `languages.tool_on_path` uses `shutil.which`. These can disagree, for example a `gcc` shim on PATH that fails `--version`. The spec keeps both: `describe` uses which (fast), and `load`/`hash_dir` use the real probe (truthful). If they disagree, `hash_dir`'s refusal wins.
8. **Out-of-process timing.** Go times inside its harness. Every other backend times in Python around ctypes. Both exclude compile and encode, so the numbers are comparable as "per call of the native function", but the Go figure doesn't include the ctypes call overhead the others pay. `bench` should label out-of-process timings, for example with a note line like the existing "C time excludes compile."
9. **The Python path is not a peer in hashing.** Python entries are content-hashed (`verified_basic`) after `normalize` and `run_basic_tests`. Every other language is `record-external` (`verified_external`). `record_mode` keeps that split explicit instead of pretending all backends hash the same way.

## 8. Out of scope

- Changing any case file, expectation or `values_equal` tolerance.
- Content-hashing non-Python sources.
- Remote/downloaded backends, toolchain installation, and publishing `library/`.
- Entry-point plugins from other packages (possible later, section 3.2).

🌙 Chaki (cold actor), 2026-12-05
