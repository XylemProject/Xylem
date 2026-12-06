"""The backend adapter contract (docs/backend-adapter-spec.md, section 2).

A backend is one language. It knows how to read a source file's xylem markers,
find its toolchain, load a function, call it, time it, and compare a result to
a case expectation. The existing callers in xylem/hasher/<lang>_caller.py stay
the source of truth; the adapters in xylem/backends/<lang>/ only delegate.

Behavior notes for this first, wrap-only step:
- Wrappers raise whatever the wrapped caller raises. The error classes below
  are the spec's vocabulary for later steps; nothing raises them yet.
- find_toolchain() returns the caller's own answer, so "" (falsy) still means
  missing for backends whose caller returns "".
"""
import math
from typing import Any, Optional, Sequence


class BackendError(RuntimeError):
    """Base for backend failures. Subclasses RuntimeError so `except RuntimeError` keeps working."""


class ToolchainMissing(BackendError):
    """The compiler/runtime is not on PATH. Never install one."""


class BuildFailed(BackendError):
    """The toolchain ran and rejected the source."""


class SignatureError(BackendError):
    """The source does not declare the function, uses an unsupported type, or arity mismatches."""


class Loaded:
    """What load() returns: the caller's wrapper plus what was asked for.

    Calling the handle calls the wrapped function directly, exactly as code
    that kept the return value of load_<lang>() did before the refactor.
    """

    __slots__ = ("language", "source_file", "function_name", "arg_count", "fn", "raw")

    def __init__(self, language: str, source_file: str, function_name: str, arg_count: int, fn, raw=None):
        self.language = language
        self.source_file = source_file
        self.function_name = function_name
        self.arg_count = arg_count
        self.fn = fn          # Python args in, Python value out
        self.raw = raw        # native callable when a backend exposes one (spec 2.3); else None

    def __call__(self, *args) -> Any:
        return self.fn(*args)

    def __repr__(self):
        return f"<Loaded {self.language} {self.function_name}/{self.arg_count} from {self.source_file}>"


class BackendAdapter:
    """Base class every backend subclasses. Each xylem/backends/<lang>/__init__.py
    defines one subclass and a module-level BACKEND instance of it.

    Importing a backend must be cheap and side-effect free: no toolchain
    probes, no compiles, no build/ directory. find_toolchain() runs lazily.
    """

    language: str = ""                     # "python", "c", "rust", ...
    source_extensions: tuple = ()          # every extension the language owns, e.g. (".c", ".h")
    tools: tuple = ()                      # names probed on PATH by `languages`, in order
    implemented: bool = True               # False = known language, no loader yet
    record_mode: str = "external"          # "content" = Python hash pipeline; "external" = record-external
    order: int = 1000                      # listing order; built-ins keep the old LANGUAGES order

    # hash-dir settings. These reproduce the per-language branches that used to
    # live in cli.hash_dir, so its output stays byte-identical.
    comment: str = "//"                    # marker prefix: "// xylem:job ..."
    hash_dir_extensions: Optional[tuple] = None   # suffixes hash-dir dispatches on (case-sensitive); None = source_extensions
    display_name: str = ""                 # "{name} <display_name> cases passed."
    missing_tool_message: str = ""         # "{name} Refused. <missing_tool_message>"
    hash_dir_flow: str = "standard"        # "standard", or "c" for C's older flow (both shelve failures)

    def dispatch_extensions(self) -> tuple:
        if self.hash_dir_extensions is None:
            return tuple(self.source_extensions)
        return tuple(self.hash_dir_extensions)

    def find_toolchain(self) -> Optional[str]:
        raise NotImplementedError

    def load(self, path: str, function: str, arg_count: int) -> Loaded:
        raise NotImplementedError

    def call(self, loaded: Loaded, args: Sequence) -> Any:
        raise NotImplementedError

    def time(self, loaded: Loaded, cases: list, iterations: int = 300) -> Optional[float]:
        raise NotImplementedError

    def values_equal(self, a: Any, b: Any) -> bool:
        """The shared rule. A backend may override only to be stricter."""
        if a == b:
            return True
        if a is None or b is None:
            return False
        try:
            return math.isclose(float(a), float(b), rel_tol=0.0, abs_tol=1e-12)
        except (TypeError, ValueError):
            return False

    def cases_path(self, path: str) -> str:
        return path + ".cases.json"

    def admit_source(self, path: str) -> Optional[dict]:
        """Read the xylem markers without compiling or running the file.

        Same parsing hash-dir always did: strip each line, last marker wins,
        a marker with an empty value counts as missing. Returns None when
        either xylem:job or xylem:function is missing.
        """
        job = ""
        function = ""
        markers = {}
        job_prefix = f"{self.comment} xylem:job "
        function_prefix = f"{self.comment} xylem:function "
        other_prefix = f"{self.comment} xylem:"
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                text = line.strip()
                if text.startswith(job_prefix):
                    job = text[len(job_prefix):].strip()
                elif text.startswith(function_prefix):
                    function = text[len(function_prefix):].strip()
                elif text.startswith(other_prefix):
                    key, _, value = text[len(other_prefix):].partition(" ")
                    if key:
                        markers[key] = value.strip()
        if not job or not function:
            return None
        return {"job": job, "function": function, "cases": self.cases_path(path), "markers": markers}

    def describe_row(self) -> dict:
        """The row shape xylem.hasher.languages.LANGUAGES has always used."""
        return {
            "language": self.language,
            "extensions": list(self.source_extensions),
            "tools": list(self.tools),
            "loader": self.implemented,
        }

    def __repr__(self):
        return f"<{type(self).__name__} {self.language} {', '.join(self.source_extensions)}>"


class CallerBackend(BackendAdapter):
    """A backend that delegates to the four uniform functions of an existing
    xylem/hasher/<lang>_caller.py: load_x(path, fn, n), call_x(path, fn, args),
    time_x(path, fn, cases), and a values_equal function.

    Subclasses set `language`, the hash-dir attributes, and implement
    find_toolchain/load/call/time/values_equal as one-line delegations.
    """

    def _handle(self, path: str, function: str, arg_count: int, fn, raw=None) -> Loaded:
        return Loaded(self.language, path, function, arg_count, fn, raw)

    def _check_iterations(self, iterations: int):
        # Every wrapped time_<lang> runs a fixed 300 timed passes. Refuse other
        # counts instead of silently ignoring them.
        if iterations != 300:
            raise NotImplementedError(f"{self.language} timing runs a fixed 300 passes, not {iterations}")
