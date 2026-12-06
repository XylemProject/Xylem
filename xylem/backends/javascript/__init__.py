"""JavaScript backend. Thin adapter over xylem/hasher/js_caller.py.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import js_caller


class JavaScriptBackend(CallerBackend):
    language = "javascript"
    source_extensions = (".js",)
    tools = ("node",)
    order = 5
    comment = "//"
    display_name = "JavaScript"
    missing_tool_message = "node is not on PATH."

    def find_toolchain(self):
        return js_caller.find_node()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, js_caller.load_js(path, function, arg_count))

    def call(self, loaded, args):
        return js_caller.call_js(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return js_caller.time_js(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return js_caller.js_values_equal(a, b)


BACKEND = JavaScriptBackend()
