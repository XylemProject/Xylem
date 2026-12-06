"""Lua backend. Thin adapter over xylem/hasher/lua_caller.py.

Lua markers use `-- xylem:job` / `-- xylem:function`.

The caller module stays the source of truth; every method delegates.
"""
from ..base import CallerBackend
from ...hasher import lua_caller


class LuaBackend(CallerBackend):
    language = "lua"
    source_extensions = (".lua",)
    tools = ("lua", "lua5.4", "lua54", "lua5.3", "lua53")
    order = 10
    comment = "--"
    display_name = "Lua"
    missing_tool_message = "lua is not on PATH."

    def find_toolchain(self):
        return lua_caller.find_lua()

    def load(self, path, function, arg_count):
        return self._handle(path, function, arg_count, lua_caller.load_lua(path, function, arg_count))

    def call(self, loaded, args):
        return lua_caller.call_lua(loaded.source_file, loaded.function_name, args)

    def time(self, loaded, cases, iterations=300):
        self._check_iterations(iterations)
        return lua_caller.time_lua(loaded.source_file, loaded.function_name, cases)

    def values_equal(self, a, b):
        return lua_caller.lua_values_equal(a, b)


BACKEND = LuaBackend()
