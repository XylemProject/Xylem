"""C++ backend. Thin adapter over xylem/hasher/cpp_caller.py.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import cpp_caller


class CppBackend(CallerBackend):
    language = "cpp"
    source_extensions = (".cpp", ".cc", ".cxx")
    tools = ("g++", "clang++")
    order = 7
    comment = "//"
    display_name = "C++"
    missing_tool_message = "g++ is not on PATH."

    def find_toolchain(self):
        return cpp_caller.find_gpp()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, cpp_caller.load_cpp(path, function, arg_count))

    def call(self, loaded, args):
        return cpp_caller.call_cpp(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return cpp_caller.time_cpp(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return cpp_caller.cpp_values_equal(a, b)


BACKEND = CppBackend()
