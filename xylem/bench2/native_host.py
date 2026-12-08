"""Pipe host for the native bench2 harness DLLs (C, C++, Rust, Zig).

The timing loop, the escape and the checksum all run inside the DLL (`xylem_bench2`); this process only speaks the
driver's line protocol and passes the case table in. ctypes overhead is outside the timed region.

    python native_host.py <dll>

DLL exports (C ABI): xylem_bench2_shape(int *arity, int *nout); xylem_bench2_call(const double *a, double *o);
int64 xylem_bench2(const double *d, int ncases, int loops, uint64 *ck).
"""
import ctypes
import os
import sys


def main(dll_path: str) -> int:
    if os.name == "nt":
        os.add_dll_directory(os.path.dirname(os.path.abspath(dll_path)))
    lib = ctypes.CDLL(os.path.abspath(dll_path))
    lib.xylem_bench2_shape.argtypes = [ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
    lib.xylem_bench2_shape.restype = None
    lib.xylem_bench2_call.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double)]
    lib.xylem_bench2_call.restype = None
    lib.xylem_bench2.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.c_int,
                                 ctypes.POINTER(ctypes.c_uint64)]
    lib.xylem_bench2.restype = ctypes.c_int64
    ar, nout = ctypes.c_int(), ctypes.c_int()
    lib.xylem_bench2_shape(ctypes.byref(ar), ctypes.byref(nout))
    arity, nout = ar.value, nout.value
    data, ncases = None, 0
    out = sys.stdout
    rd = sys.stdin
    while True:
        line = rd.readline()
        if not line:
            return 0
        f = line.split()
        if not f:
            continue
        try:
            if f[0] == "quit":
                return 0
            if f[0] == "cases":
                ncases, a = int(f[1]), int(f[2])
                if a != arity:
                    raise ValueError(f"harness arity {arity}, cases arity {a}")
                vals = []
                for _ in range(ncases):
                    vals.extend(float(x) for x in rd.readline().split())
                data = (ctypes.c_double * max(1, len(vals)))(*vals)
                out.write("ok\n")
            elif f[0] == "call":
                c = int(f[1])
                o = (ctypes.c_double * nout)()
                lib.xylem_bench2_call(ctypes.cast(ctypes.byref(data, c * arity * 8), ctypes.POINTER(ctypes.c_double)), o)
                out.write("ok %d %s\n" % (nout, " ".join(repr(x) for x in o)))
            elif f[0] == "bench2":
                ck = ctypes.c_uint64()
                ns = lib.xylem_bench2(data, ncases, int(f[1]), ctypes.byref(ck))
                out.write("ok %d %d\n" % (ns, ck.value))
            else:
                out.write("err unknown request\n")
        except Exception as e:  # report, keep serving
            out.write("err %s\n" % str(e).replace("\n", " "))
        out.flush()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
