"""Java backend. Thin adapter over xylem/hasher/java_caller.py.

The toolchain check is find_javac() and then find_java(), short-circuiting
in that order, exactly as the old hash-dir branch did.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import java_caller


class JavaBackend(CallerBackend):
    language = "java"
    source_extensions = (".java",)
    tools = ("javac",)
    order = 6
    comment = "//"
    display_name = "Java"
    missing_tool_message = "javac or java is not on PATH."

    def find_toolchain(self):
        tool_0 = java_caller.find_javac()
        if not tool_0:
            return tool_0
        tool_1 = java_caller.find_java()
        if not tool_1:
            return tool_1
        return tool_0

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, java_caller.load_java(path, function, arg_count))

    def call(self, loaded, args):
        return java_caller.call_java(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return java_caller.time_java(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return java_caller.java_values_equal(a, b)


BACKEND = JavaBackend()
