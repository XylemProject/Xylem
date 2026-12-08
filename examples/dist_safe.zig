// xylem:job xylem:math.dist_safe
// xylem:function dist_safe_zig

const std = @import("std");

export fn dist_safe_zig(x1: f64, y1: f64, x2: f64, y2: f64) f64 {
    if (!std.math.isFinite(x1) or !std.math.isFinite(y1) or !std.math.isFinite(x2) or !std.math.isFinite(y2)) {
        return std.math.nan(f64);
    }
    return std.math.hypot(x2 - x1, y2 - y1);
}
