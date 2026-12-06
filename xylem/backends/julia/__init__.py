"""Julia backend. Thin adapter over xylem/hasher/julia_caller.py.

Julia markers use `# xylem:job` / `# xylem:function`.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import julia_caller


class JuliaBackend(CallerBackend):
    language = "julia"
    source_extensions = (".jl",)
    tools = ("julia",)
    order = 13
    comment = "#"
    display_name = "Julia"
    missing_tool_message = "julia is not on PATH."

    def find_toolchain(self):
        return julia_caller.find_julia()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, julia_caller.load_julia(path, function, arg_count))

    def call(self, loaded, args):
        return julia_caller.call_julia(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return julia_caller.time_julia(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return julia_caller.julia_values_equal(a, b)


BACKEND = JuliaBackend()
