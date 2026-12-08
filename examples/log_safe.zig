// xylem:job xylem:math.log_safe
// xylem:function log_safe_zig

const std = @import("std");

export fn log_safe_zig(x: f64) f64 {
    if (!std.math.isFinite(x) or x <= 0.0) { return std.math.nan(f64); }
    return @log(x);
}
