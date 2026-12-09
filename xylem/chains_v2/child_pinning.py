"""P5-today child-process pinning (task 2026-12-08-1230 §3d, Chasen 2026-12-08 12:20-12:25).

P5-today dispatches through Xylem's registry, so pipe backends (H3) run as child processes of the benchmark harness.
bench2 pins the harness to one logical CPU (driver.pin_choice(), High priority). Every child goes on that SAME CPU:
the setup measures **pinned serial dispatch, not real-world parallel**. That is the architecture's cost without
scheduler noise, not OS variance.

How (Windows; a no-op elsewhere, and when XYLEM_BENCH2_NOPIN=1, which also unpins the parent):
  pin_self()       at import of the generated P5-today module, BEFORE any backend loads. The harness pins itself to
                   the driver's CPU, so every child it starts afterwards inherits that affinity. That includes a
                   harness the pool evicts and restarts mid-run (hasher/harness_pool.py). It also gives the timing
                   pool (harness_pool.TIMING) a pinner, so a harness that pool starts later gets the same CPU and
                   High priority right away (priority is not inherited).
  pin_children()   after the loads: walks every live descendant and applies the same CPU + High priority (affinity
                   is inherited, priority class is not). Returns one record per descendant, so it's checkable.

Uses driver.pin_choice() / driver.pin_process(), so the CPU choice (XYLEM_BENCH2_CPU override included) is the
driver's own. The driver is not modified.
"""
from __future__ import annotations

import os

from ..bench2 import driver as D
from ..hasher import harness_pool

NOTE = "pinned serial dispatch, not real-world parallel (host + every child process on one CPU)"


def target_cpu() -> int | None:
    """The CPU the harness and its children share, or None when pinning is off or unavailable."""
    if os.name != "nt" or os.environ.get("XYLEM_BENCH2_NOPIN") == "1":
        return None
    return D.pin_choice()


def pin_self() -> int | None:
    """Pin this process to target_cpu() (idempotent with the driver's own pin). Returns the CPU, or None."""
    cpu = target_cpu()
    if cpu is None:
        return None
    if not D.pin_process(os.getpid(), cpu):
        return None
    harness_pool.TIMING.set_pinner(lambda pid: D.pin_process(pid, cpu))
    return cpu


def _process_table() -> list:
    """[(pid, parent_pid, exe_name)] for every process (Toolhelp snapshot)."""
    import ctypes
    from ctypes import wintypes

    class PROCESSENTRY32W(ctypes.Structure):
        _fields_ = [("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD), ("th32ProcessID", wintypes.DWORD),
                    ("th32DefaultHeapID", ctypes.c_size_t), ("th32ModuleID", wintypes.DWORD),
                    ("cntThreads", wintypes.DWORD), ("th32ParentProcessID", wintypes.DWORD),
                    ("pcPriClassBase", ctypes.c_long), ("dwFlags", wintypes.DWORD),
                    ("szExeFile", ctypes.c_wchar * 260)]

    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.CreateToolhelp32Snapshot.restype = ctypes.c_void_p
    k32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
    k32.Process32FirstW.argtypes = [ctypes.c_void_p, ctypes.POINTER(PROCESSENTRY32W)]
    k32.Process32NextW.argtypes = [ctypes.c_void_p, ctypes.POINTER(PROCESSENTRY32W)]
    k32.CloseHandle.argtypes = [ctypes.c_void_p]
    snap = k32.CreateToolhelp32Snapshot(0x00000002, 0)  # TH32CS_SNAPPROCESS
    if not snap or snap == ctypes.c_void_p(-1).value:
        return []
    out = []
    try:
        e = PROCESSENTRY32W()
        e.dwSize = ctypes.sizeof(PROCESSENTRY32W)
        ok = k32.Process32FirstW(snap, ctypes.byref(e))
        while ok:
            out.append((e.th32ProcessID, e.th32ParentProcessID, e.szExeFile))
            ok = k32.Process32NextW(snap, ctypes.byref(e))
    finally:
        k32.CloseHandle(snap)
    return out


def _proc_info(pid: int):
    """(creation time as a FILETIME int, affinity mask) of a process, or None if it can't be opened."""
    import ctypes
    from ctypes import wintypes
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.OpenProcess.restype = ctypes.c_void_p
    k32.GetProcessTimes.argtypes = [ctypes.c_void_p] + [ctypes.POINTER(wintypes.FILETIME)] * 4
    k32.GetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_size_t),
                                           ctypes.POINTER(ctypes.c_size_t)]
    k32.CloseHandle.argtypes = [ctypes.c_void_p]
    h = k32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return None
    try:
        t = [wintypes.FILETIME() for _ in range(4)]
        if not k32.GetProcessTimes(h, *[ctypes.byref(x) for x in t]):
            return None
        proc_mask, sys_mask = ctypes.c_size_t(), ctypes.c_size_t()
        if not k32.GetProcessAffinityMask(h, ctypes.byref(proc_mask), ctypes.byref(sys_mask)):
            return None
        return (t[0].dwHighDateTime << 32) | t[0].dwLowDateTime, proc_mask.value
    finally:
        k32.CloseHandle(h)


def descendants(root: int | None = None) -> list:
    """[(pid, exe_name)] of every live descendant of `root` (default: this process). A process counts only if it
    was created after its parent, so a stale parent id that Windows reused is not followed."""
    if os.name != "nt":
        return []
    root = os.getpid() if root is None else root
    table = _process_table()
    kids: dict = {}
    for pid, ppid, name in table:
        if pid != ppid:
            kids.setdefault(ppid, []).append((pid, name))
    created = {}
    out, todo = [], [root]
    while todo:
        parent = todo.pop()
        if parent not in created:
            info = _proc_info(parent)
            created[parent] = info[0] if info else None
        for pid, name in kids.get(parent, []):
            info = _proc_info(pid)
            if info is None or (created[parent] is not None and info[0] < created[parent]):
                continue
            created[pid] = info[0]
            out.append((pid, name))
            todo.append(pid)
    return out


def affinity(pid: int) -> int | None:
    if os.name != "nt":
        return None
    info = _proc_info(pid)
    return info[1] if info else None


def pin_children(cpu: int | None) -> list:
    """Put every descendant on `cpu` (same CPU + priority as the parent). Returns
    [{"pid", "exe", "mask_before", "pinned"}]; [] when cpu is None (pinning off)."""
    if cpu is None:
        return []
    want = 1 << cpu
    out = []
    for pid, name in descendants():
        before = affinity(pid)
        ok = D.pin_process(pid, cpu) and affinity(pid) == want  # always applied: priority isn't inherited
        out.append({"pid": pid, "exe": name, "mask_before": before, "pinned": bool(ok)})
    return out
