// xylem:job xylem:math.cbrt
// xylem:function cbrt_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn cbrt_zig(x: f64) f64 {
    return std.math.copysign(cPow(@abs(x), 1.0 / 3.0), x);
}
