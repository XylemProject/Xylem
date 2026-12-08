// xylem:job xylem:math.log1p
// xylem:function log1p_zig

const std = @import("std");

export fn log1p_zig(x: f64) f64 {
    if (!std.math.isFinite(x) or x <= -1.0) { return std.math.nan(f64); }
    return std.math.log1p(x);
}
