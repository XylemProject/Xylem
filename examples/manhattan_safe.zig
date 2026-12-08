// xylem:job xylem:math.manhattan_safe
// xylem:function manhattan_safe_zig

const std = @import("std");

export fn manhattan_safe_zig(x1: f64, y1: f64, x2: f64, y2: f64) f64 {
    if (!std.math.isFinite(x1) or !std.math.isFinite(y1) or !std.math.isFinite(x2) or !std.math.isFinite(y2)) {
        return std.math.nan(f64);
    }
    return @abs(x2 - x1) + @abs(y2 - y1);
}
