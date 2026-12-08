// xylem:job xylem:math.inverse_lerp_safe
// xylem:function inverse_lerp_safe_zig

const std = @import("std");

export fn inverse_lerp_safe_zig(a: f64, b: f64, x: f64) f64 {
    if (!std.math.isFinite(a) or !std.math.isFinite(b) or !std.math.isFinite(x) or a == b) {
        return std.math.nan(f64);
    }
    return (x - a) / (b - a);
}
