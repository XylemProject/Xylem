"""Python backend.

Python is not a record-external language: hash-dir runs it through the
content pipeline (report -> run_basic_tests -> hash-function), and that body
in cli.hash_dir is unchanged. record_mode = "content" is what tells hash-dir
to take that path.

load() delegates to cli.load_entry_function, imported lazily because cli
imports the registry. Python's cases file is <stem>.cases.json, not
<file>.cases.json (spec 2.2, cases_path).
"""
import os
import shutil
import sys
import time as _time

from ..base import BackendAdapter, Loaded


def find_python():
    """The interpreter running Xylem, else python3/python on PATH, else None.

    sys.executable first: it is always the right interpreter, and it exists
    on systems that only ship `python3` (most Linux) where `python` is absent.
    """
    if sys.executable:
        return sys.executable
    for name in ("python3", "python"):
        path = shutil.which(name)
        if path:
            return path
    return None


class PythonBackend(BackendAdapter):
    language = "python"
    source_extensions = (".py",)
    tools = ("python3", "python")
    order = 0
    record_mode = "content"
    comment = "#"
    display_name = "Python"
    missing_tool_message = "python is not on PATH."

    def find_toolchain(self):
        # The interpreter running Xylem is the toolchain.
        return find_python()

    def cases_path(self, path):
        return os.path.splitext(path)[0] + ".cases.json"

    def admit_source(self, path):
        """Python has no header markers. The function comes from parse_file;
        job comes from CLI flags, so it is "" here."""
        from ...hasher.parser import parse_file
        parsed = parse_file(path)
        if not parsed or not parsed.get("function_name"):
            return None
        return {"job": "", "function": parsed["function_name"], "cases": self.cases_path(path), "markers": {}}

    def load(self, path, function, arg_count):
        from ...cli import load_entry_function
        fn = load_entry_function({"source_file": path, "function_name": function})
        return Loaded(self.language, path, function, arg_count, fn, raw=fn)

    def call(self, loaded, args):
        return loaded(*args)

    def time(self, loaded, cases, iterations=300):
        """Same loop as cli.time_cases, over the given cases, except that every
        result is kept in a sink, like the other backends' bench loops."""
        if not cases:
            return None
        calls = [(case.get("args") or []) for case in cases]
        fn = loaded.fn
        sink = None
        for args in calls:
            sink = fn(*args)
        start = _time.perf_counter()
        for _ in range(iterations):
            for args in calls:
                sink = fn(*args)
        elapsed = _time.perf_counter() - start
        del sink
        return round((elapsed / (iterations * max(len(calls), 1))) * 1_000_000, 3)


BACKEND = PythonBackend()
