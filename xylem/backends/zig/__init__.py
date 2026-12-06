"""Zig backend. Thin adapter over xylem/hasher/zig_caller.py.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import zig_caller


class ZigBackend(CallerBackend):
    language = "zig"
    source_extensions = (".zig",)
    tools = ("zig",)
    order = 4
    comment = "//"
    display_name = "Zig"
    missing_tool_message = "zig is not on PATH."

    def find_toolchain(self):
        return zig_caller.find_zig()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, zig_caller.load_zig(path, function, arg_count))

    def call(self, loaded, args):
        return zig_caller.call_zig(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return zig_caller.time_zig(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return zig_caller.zig_values_equal(a, b)


BACKEND = ZigBackend()
