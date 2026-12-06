"""Ruby backend. Thin adapter over xylem/hasher/ruby_caller.py.

Ruby markers use `# xylem:job` / `# xylem:function`.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import ruby_caller


class RubyBackend(CallerBackend):
    language = "ruby"
    source_extensions = (".rb",)
    tools = ("ruby",)
    order = 12
    comment = "#"
    display_name = "Ruby"
    missing_tool_message = "ruby is not on PATH."

    def find_toolchain(self):
        return ruby_caller.find_ruby()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, ruby_caller.load_ruby(path, function, arg_count))

    def call(self, loaded, args):
        return ruby_caller.call_ruby(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return ruby_caller.time_ruby(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return ruby_caller.ruby_values_equal(a, b)


BACKEND = RubyBackend()
