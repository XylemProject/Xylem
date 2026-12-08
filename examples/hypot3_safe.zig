// xylem:job xylem:math.hypot3_safe
// xylem:function hypot3_safe_zig

const std = @import("std");

export fn hypot3_safe_zig(a: f64, b: f64, c: f64) f64 {
    if (!std.math.isFinite(a) or !std.math.isFinite(b) or !std.math.isFinite(c)) {
        return std.math.nan(f64);
    }
    return @sqrt(a * a + b * b + c * c);
}
