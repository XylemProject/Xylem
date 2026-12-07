import os
import shutil

from ..backends.registry import list_backends
from ..backends.python import find_python

# One row per language, built from the backend registry (xylem/backends/<lang>/).
# A loader is code in this repo. A tool is a compiler on PATH.
# Unknown extensions are not added here automatically: a language exists only
# when its backend folder does.
LANGUAGES = [backend.describe_row() for backend in list_backends()]

_PYTHON_TOOLS = ("python", "python3")


def tool_on_path(names):
    # Python's tool is the interpreter running Xylem, whatever it is named.
    if any(name in _PYTHON_TOOLS for name in names):
        found = find_python()
        if found:
            return found
    for name in names:
        if shutil.which(name):
            return name
    return ""


def language_for_path(path: str):
    lower = (path or "").lower()
    for row in LANGUAGES:
        if any(lower.endswith(ext) for ext in row["extensions"]):
            return row
    return None


def describe_languages():
    """One line per registered backend. Probes with shutil.which, not by running the tool."""
    lines = []
    for backend in list_backends():
        tool = tool_on_path(backend.tools)
        if backend.implemented and tool:
            state = f"callable via {tool}"
        elif backend.implemented:
            state = "loader exists, tool missing"
        elif tool:
            state = f"{tool} found, no loader yet"
        else:
            state = "no loader, tool missing"
        exts = ", ".join(backend.source_extensions)
        lines.append(f"{backend.language:8} {exts:12} {state}")
    return lines


def admit_source(path: str):
    """Say what Xylem can do with a file. Does not download a compiler or invent a loader."""
    row = language_for_path(path)
    if row is None:
        return {"ok": False, "reason": "unknown language, no loader"}
    tool = tool_on_path(row["tools"])
    if not row["loader"]:
        return {"ok": False, "language": row["language"], "reason": "known language, no loader yet"}
    if not tool:
        return {"ok": False, "language": row["language"], "reason": "loader exists, tool missing"}
    return {"ok": True, "language": row["language"], "tool": tool}
