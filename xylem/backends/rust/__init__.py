"""Rust backend. Thin adapter over xylem/hasher/rust_caller.py.

rust_values_equal lives in xylem/cli.py, which this package must not import
(cli imports the registry). values_equal below is a verbatim copy of its body.
load_rust returns (raw ctypes fn, kind), not a wrapper. The handle's .raw is
that ctypes fn; calling the handle goes through call_rust, which is what
hash-dir always used for Rust.

The caller module stays the source of truth; every method delegates.
"""
import math

from ..base import CallerBackend
from ...hasher import multivalue, rust_caller


class RustBackend(CallerBackend):
    language = "rust"
    source_extensions = (".rs",)
    tools = ("rustc",)
    order = 2
    comment = "//"
    display_name = "Rust"
    missing_tool_message = "rustc is not on PATH."

    def find_toolchain(self):
        return rust_caller.find_rustc()

    def load(self, path, function, arg_count):
        raw, _kind = rust_caller.load_rust(path, function, arg_count)
        fn = lambda *args: rust_caller.call_rust(path, function, list(args))
        return self._handle(path, function, arg_count, fn, raw)

    def call(self, loaded, args):
        return rust_caller.call_rust(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return rust_caller.time_rust(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b) -> bool:
        # Same as cli.rust_values_equal: a struct result (a list) is compared
        # item by item with the scalar rule below.
        return multivalue.compare(a, b, _scalar_equal)


def _scalar_equal(a, b) -> bool:
    # Verbatim body of cli._rust_scalar_equal (no separate None check).
    if a == b:
        return True
    try:
        return math.isclose(float(a), float(b), rel_tol=0.0, abs_tol=1e-12)
    except (TypeError, ValueError):
        return False


BACKEND = RustBackend()
