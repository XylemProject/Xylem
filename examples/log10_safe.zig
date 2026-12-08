// xylem:job xylem:math.log10_safe
// xylem:function log10_safe_zig

const std = @import("std");

export fn log10_safe_zig(x: f64) f64 {
    if (!std.math.isFinite(x) or x <= 0.0) { return std.math.nan(f64); }
    return @log10(x);
}
