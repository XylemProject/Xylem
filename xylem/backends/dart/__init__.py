"""Dart backend. Thin adapter over xylem/hasher/dart_caller.py.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import dart_caller


class DartBackend(CallerBackend):
    language = "dart"
    source_extensions = (".dart",)
    tools = ("dart",)
    order = 16
    comment = "//"
    display_name = "Dart"
    missing_tool_message = "dart is not on PATH."

    def find_toolchain(self):
        return dart_caller.find_dart()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, dart_caller.load_dart(path, function, arg_count))

    def call(self, loaded, args):
        return dart_caller.call_dart(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return dart_caller.time_dart(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return dart_caller.dart_values_equal(a, b)


BACKEND = DartBackend()
