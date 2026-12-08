// xylem:job xylem:math.inverse_lerp_unclamped
// xylem:function inverse_lerp_unclamped_zig

const std = @import("std");

export fn inverse_lerp_unclamped_zig(a: f64, b: f64, x: f64) f64 {
    if (a == b) {
        return std.math.nan(f64);
    }
    return (x - a) / (b - a);
}
