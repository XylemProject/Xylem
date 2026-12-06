"""Nim backend. Thin adapter over xylem/hasher/nim_caller.py.

Nim markers use `# xylem:job` / `# xylem:function`.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import nim_caller


class NimBackend(CallerBackend):
    language = "nim"
    source_extensions = (".nim",)
    tools = ("nim",)
    order = 15
    comment = "#"
    display_name = "Nim"
    missing_tool_message = "nim is not on PATH."

    def find_toolchain(self):
        return nim_caller.find_nim()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, nim_caller.load_nim(path, function, arg_count))

    def call(self, loaded, args):
        return nim_caller.call_nim(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return nim_caller.time_nim(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return nim_caller.nim_values_equal(a, b)


BACKEND = NimBackend()
