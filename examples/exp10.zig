// xylem:job xylem:math.exp10
// xylem:function exp10_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn exp10_zig(x: f64) f64 {
    return cPow(10.0, x);
}
