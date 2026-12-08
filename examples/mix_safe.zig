// xylem:job xylem:math.mix_safe
// xylem:function mix_safe_zig

const std = @import("std");

export fn mix_safe_zig(a: f64, b: f64, t: f64) f64 {
    if (!std.math.isFinite(a) or !std.math.isFinite(b) or !std.math.isFinite(t)) {
        return std.math.nan(f64);
    }
    return a + (b - a) * t;
}
