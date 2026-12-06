"""Kotlin backend. Thin adapter over xylem/hasher/kotlin_caller.py.

The toolchain check is find_kotlinc(), find_javac(), find_java(), short-
circuiting in that order, exactly as the old hash-dir branch did. javac and
java come from java_caller, the same functions cli.py imported.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import kotlin_caller, java_caller


class KotlinBackend(CallerBackend):
    language = "kotlin"
    source_extensions = (".kt", ".kts")
    tools = ("kotlinc",)
    order = 8
    comment = "//"
    display_name = "Kotlin"
    missing_tool_message = "kotlinc, javac, or java is not on PATH."

    def find_toolchain(self):
        tool_0 = kotlin_caller.find_kotlinc()
        if not tool_0:
            return tool_0
        tool_1 = java_caller.find_javac()
        if not tool_1:
            return tool_1
        tool_2 = java_caller.find_java()
        if not tool_2:
            return tool_2
        return tool_0

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, kotlin_caller.load_kotlin(path, function, arg_count))

    def call(self, loaded, args):
        return kotlin_caller.call_kotlin(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return kotlin_caller.time_kotlin(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return kotlin_caller.kotlin_values_equal(a, b)


BACKEND = KotlinBackend()
