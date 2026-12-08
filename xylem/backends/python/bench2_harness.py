# bench2 harness: Python (Tier I, float-sum). Protocol and policy: xylem/bench2/driver.py.
# python -I bench2_harness.py <port.py | @identity | @light | @heavy> <function> <arity>
import importlib.util
import sys
import time


def xylem_bench_identity(x):
    return x


def xylem_bench_light(x):
    return x + 1.0


def xylem_bench_heavy(x):
    for _ in range(64):
        x = x * 1.0000001 + 0.5
    return x


def load(sel, name):
    if sel.startswith("@"):
        return globals()["xylem_bench_" + sel[1:]]
    spec = importlib.util.spec_from_file_location("xy_bench2_port", sel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, name)


def bench2_scalar(fn, cases, loops):
    acc = 0.0
    t0 = time.perf_counter_ns()
    for _ in range(loops):
        for args in cases:
            acc += fn(*args)
    return time.perf_counter_ns() - t0, acc


def bench2_multi(fn, cases, loops):
    acc = 0.0
    t0 = time.perf_counter_ns()
    for _ in range(loops):
        for args in cases:
            for x in fn(*args):
                acc += x
    return time.perf_counter_ns() - t0, acc


def main():
    fn = load(sys.argv[1], sys.argv[2])
    rd, out = sys.stdin, sys.stdout
    cases, bench = [], bench2_scalar
    while True:
        line = rd.readline()
        if not line:
            return
        f = line.split()
        if not f:
            continue
        try:
            if f[0] == "quit":
                return
            if f[0] == "cases":
                n = int(f[1])
                cases = [tuple(float(x) for x in rd.readline().split()) for _ in range(n)]
                multi = n > 0 and isinstance(fn(*cases[0]), (tuple, list))
                bench = bench2_multi if multi else bench2_scalar
                out.write("ok\n")
            elif f[0] == "call":
                r = fn(*cases[int(f[1])])
                vals = list(r) if isinstance(r, (tuple, list)) else [r]
                out.write("ok %d %s\n" % (len(vals), " ".join(repr(float(v)) for v in vals)))
            elif f[0] == "bench2":
                ns, acc = bench(fn, cases, int(f[1]))
                out.write("ok %d %r\n" % (ns, acc))
            else:
                out.write("err unknown request\n")
        except Exception as e:  # noqa: BLE001
            out.write("err %s\n" % str(e).replace("\n", " "))
        out.flush()


if __name__ == "__main__":
    main()
