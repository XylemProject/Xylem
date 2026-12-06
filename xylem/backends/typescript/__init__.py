"""TypeScript backend. Thin adapter over xylem/hasher/ts_caller.py.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import ts_caller


class TypeScriptBackend(CallerBackend):
    language = "typescript"
    source_extensions = (".ts",)
    tools = ("deno",)
    order = 11
    comment = "//"
    display_name = "TypeScript"
    missing_tool_message = "deno is not on PATH."

    def find_toolchain(self):
        return ts_caller.find_deno()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, ts_caller.load_ts(path, function, arg_count))

    def call(self, loaded, args):
        return ts_caller.call_ts(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return ts_caller.time_ts(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return ts_caller.ts_values_equal(a, b)


BACKEND = TypeScriptBackend()
