// xylem:job xylem:math.copysign
// xylem:function copysign_zig

const std = @import("std");

export fn copysign_zig(x: f64, y: f64) f64 {
    if (!std.math.isFinite(x) or !std.math.isFinite(y)) { return std.math.nan(f64); }
    if (y < 0.0) { return -@abs(x); }
    return @abs(x);
}
