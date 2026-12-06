"""C backend. Thin adapter over xylem/hasher/c_caller.py.

C keeps its own hash-dir flow (hash_dir_flow = "c"): it prints "--- <name>"
before the gcc check, calls the handle returned by load_c directly, and
uses its own failure wording. (Every backend shelves failing sources to
library/_untested/; C's flow did it first.) C owns ".h" for `languages`,
but hash-dir only ever dispatched ".c", so hash_dir_extensions stays (".c",).

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import c_caller


class CBackend(CallerBackend):
    language = "c"
    source_extensions = (".c", ".h")
    tools = ("gcc", "clang")
    order = 1
    comment = "//"
    hash_dir_extensions = (".c",)
    display_name = "C"
    missing_tool_message = "gcc not on PATH."
    hash_dir_flow = "c"

    def find_toolchain(self):
        return c_caller.find_gcc()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, c_caller.load_c(path, function, arg_count))

    def call(self, loaded, args):
        return c_caller.call_c(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return c_caller.time_c(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return c_caller.c_values_equal(a, b)


BACKEND = CBackend()
