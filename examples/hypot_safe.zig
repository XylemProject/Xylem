// xylem:job xylem:math.hypot_safe
// xylem:function hypot_safe_zig

const std = @import("std");

export fn hypot_safe_zig(a: f64, b: f64) f64 {
    if (!std.math.isFinite(a) or !std.math.isFinite(b)) { return std.math.nan(f64); }
    return std.math.hypot(a, b);
}
