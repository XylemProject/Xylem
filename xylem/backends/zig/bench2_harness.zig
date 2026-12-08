// bench2 harness: Zig (Tier N, u64 bit sum) [doNotOptimizeAway+u64sum]. Protocol and policy: xylem/bench2/driver.py.
//
// xylem/bench2/langs.py concatenates <port>.zig + this file + a generated glue into one source, built with
// `zig build-lib -dynamic -O ReleaseFast`:
//     const XY_ARITY: usize = n; const XY_NOUT: usize = w;
//     inline fn xy_call(a: [*]const f64, o: *[XY_NOUT]f64) void { o[0] = fn(a[0], ...); }
// Names are xy_-prefixed so they can't clash with the port's own declarations (e.g. its `std`).
// Not @fence: removed from the language in 0.14, and a fence isn't a DCE barrier. QPC called directly, as zig_caller
// does, because std.time's clock API moved between releases.

const xy_std = @import("std");
const xy_builtin = @import("builtin");

fn xylem_bench_identity(x: f64) f64 {
    return x;
}
fn xylem_bench_light(x: f64) f64 {
    return x + 1.0;
}
fn xylem_bench_heavy(x0: f64) f64 {
    var x = x0;
    var k: usize = 0;
    while (k < 64) : (k += 1) x = x * 1.0000001 + 0.5;
    return x;
}

const XyKernel32 = struct {
    extern "kernel32" fn QueryPerformanceCounter(count: *i64) callconv(.winapi) c_int;
    extern "kernel32" fn QueryPerformanceFrequency(freq: *i64) callconv(.winapi) c_int;
};
const XyTimespec = extern struct { sec: isize, nsec: isize };
const XyLibc = struct {
    extern "c" fn clock_gettime(clock: c_int, ts: *XyTimespec) c_int;
};
fn xy_now_ns() i64 {
    if (comptime xy_builtin.os.tag == .windows) {
        var count: i64 = 0;
        var freq: i64 = 1;
        _ = XyKernel32.QueryPerformanceCounter(&count);
        _ = XyKernel32.QueryPerformanceFrequency(&freq);
        return @divTrunc(count, freq) * 1_000_000_000 + @divTrunc(@mod(count, freq) * 1_000_000_000, freq);
    } else {
        var ts: XyTimespec = undefined;
        const monotonic: c_int = if (comptime xy_builtin.os.tag == .macos) 6 else 1;
        _ = XyLibc.clock_gettime(monotonic, &ts);
        return @as(i64, ts.sec) * 1_000_000_000 + @as(i64, ts.nsec);
    }
}

var xy_sink_ck: u64 = 0;

export fn xylem_bench2_shape(arity: *c_int, nout: *c_int) void {
    arity.* = @intCast(XY_ARITY);
    nout.* = @intCast(XY_NOUT);
}

export fn xylem_bench2_call(a: [*]const f64, o: [*]f64) void {
    var tmp: [XY_NOUT]f64 = undefined;
    xy_call(a, &tmp);
    for (tmp, 0..) |v, k| o[k] = v;
}

export fn xylem_bench2(d: [*]const f64, n: c_int, loops: c_int, ck: *u64) i64 {
    _ = &xylem_bench_identity;
    _ = &xylem_bench_light;
    _ = &xylem_bench_heavy;
    const nn: usize = @intCast(n);
    const ll: usize = @intCast(loops);
    var acc: u64 = 0;
    var o: [XY_NOUT]f64 = undefined;
    var dp: [*]const f64 = d;
    const t0 = xy_now_ns();
    var l: usize = 0;
    while (l < ll) : (l += 1) {
        xy_std.mem.doNotOptimizeAway(&dp); // pointer escapes to asm with a memory clobber: opaque args per pass
        var c: usize = 0;
        while (c < nn) : (c += 1) {
            xy_call(dp + c * XY_ARITY, &o);
            for (o) |r| {
                xy_std.mem.doNotOptimizeAway(r);
                acc +%= @as(u64, @bitCast(r));
            }
        }
    }
    const el = xy_now_ns() - t0;
    @as(*volatile u64, &xy_sink_ck).* = acc; // once per batch
    ck.* = acc;
    return el;
}
