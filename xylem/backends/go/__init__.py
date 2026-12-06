"""Go backend. Thin adapter over xylem/hasher/go_caller.py.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import go_caller


class GoBackend(CallerBackend):
    language = "go"
    source_extensions = (".go",)
    tools = ("go",)
    order = 3
    comment = "//"
    display_name = "Go"
    missing_tool_message = "go is not on PATH."

    def find_toolchain(self):
        return go_caller.find_go()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, go_caller.load_go(path, function, arg_count))

    def call(self, loaded, args):
        return go_caller.call_go(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return go_caller.time_go(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return go_caller.go_values_equal(a, b)


BACKEND = GoBackend()
