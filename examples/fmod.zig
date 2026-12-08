// xylem:job xylem:math.fmod
// xylem:function fmod_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn fmod_zig(x: f64, y: f64) f64 {
    if (!std.math.isFinite(x) or !std.math.isFinite(y) or y == 0.0) { return std.math.nan(f64); }
    return cFmod(x, y);
}
