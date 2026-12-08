// xylem:job xylem:math.remap_unclamped
// xylem:function remap_unclamped_zig

const std = @import("std");

export fn remap_unclamped_zig(x: f64, in_min: f64, in_max: f64, out_min: f64, out_max: f64) f64 {
    if (in_min == in_max) {
        return std.math.nan(f64);
    }
    return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min);
}
