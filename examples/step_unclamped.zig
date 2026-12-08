// xylem:job xylem:math.step_unclamped
// xylem:function step_unclamped_zig

const std = @import("std");

export fn step_unclamped_zig(edge: f64, x: f64, width: f64) f64 {
    if (width <= 0.0) {
        return std.math.nan(f64);
    }
    return (x - edge) / width + 0.5;
}
