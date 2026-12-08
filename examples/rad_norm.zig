// xylem:job xylem:math.rad_norm
// xylem:function rad_norm_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn rad_norm_zig(r: f64) f64 {
    const tau: f64 = 6.28318530717958647692;
    var v: f64 = cFmod(r, tau);
    if (v < 0.0) { v += tau; }
    return v;
}
