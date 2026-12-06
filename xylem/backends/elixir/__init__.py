"""Elixir backend. Thin adapter over xylem/hasher/elixir_caller.py.

Elixir markers use `# xylem:job` / `# xylem:function`.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import elixir_caller


class ElixirBackend(CallerBackend):
    language = "elixir"
    source_extensions = (".ex", ".exs")
    tools = ("elixir",)
    order = 14
    comment = "#"
    display_name = "Elixir"
    missing_tool_message = "elixir is not on PATH."

    def find_toolchain(self):
        return elixir_caller.find_elixir()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, elixir_caller.load_elixir(path, function, arg_count))

    def call(self, loaded, args):
        return elixir_caller.call_elixir(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return elixir_caller.time_elixir(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return elixir_caller.elixir_values_equal(a, b)


BACKEND = ElixirBackend()
