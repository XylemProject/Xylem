// xylem:job xylem:math.expm1
// xylem:function expm1_zig

const std = @import("std");

export fn expm1_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) { return std.math.nan(f64); }
    return std.math.expm1(x);
}
