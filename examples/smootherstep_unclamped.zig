// xylem:job xylem:math.smootherstep_unclamped
// xylem:function smootherstep_unclamped_zig

const std = @import("std");

export fn smootherstep_unclamped_zig(edge0: f64, edge1: f64, x: f64) f64 {
    if (edge0 == edge1) {
        return std.math.nan(f64);
    }
    const t: f64 = (x - edge0) / (edge1 - edge0);
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
}
