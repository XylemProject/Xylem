"""C# backend. Thin adapter over xylem/hasher/csharp_caller.py.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import csharp_caller


class CSharpBackend(CallerBackend):
    language = "csharp"
    source_extensions = (".cs",)
    tools = ("dotnet",)
    order = 9
    comment = "//"
    display_name = "C#"
    missing_tool_message = "dotnet is not on PATH."

    def find_toolchain(self):
        return csharp_caller.find_dotnet()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, csharp_caller.load_cs(path, function, arg_count))

    def call(self, loaded, args):
        return csharp_caller.call_cs(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return csharp_caller.time_cs(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return csharp_caller.cs_values_equal(a, b)


BACKEND = CSharpBackend()
