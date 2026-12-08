// xylem:job xylem:math.log2_safe
// xylem:function log2_safe_zig

const std = @import("std");

export fn log2_safe_zig(x: f64) f64 {
    if (!std.math.isFinite(x) or x <= 0.0) { return std.math.nan(f64); }
    return @log2(x);
}
