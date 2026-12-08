// xylem:job xylem:math.deg_lerp_safe
// xylem:function deg_lerp_safe_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

fn euclid_mod(x: f64, period: f64) f64 {
    var r: f64 = cFmod(x, period);
    if ((r < 0.0 and period > 0.0) or (r > 0.0 and period < 0.0)) {
        r += period;
    }
    return r;
}

export fn deg_lerp_safe_zig(a: f64, b: f64, t: f64) f64 {
    if (!std.math.isFinite(a) or !std.math.isFinite(b) or !std.math.isFinite(t)) {
        return std.math.nan(f64);
    }
    const turn: f64 = 360.0;
    const half: f64 = 180.0;
    const d: f64 = euclid_mod(b - a + half, turn) - half;
    return a + d * t;
}
