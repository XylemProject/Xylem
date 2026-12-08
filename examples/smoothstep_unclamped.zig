// xylem:job xylem:math.smoothstep_unclamped
// xylem:function smoothstep_unclamped_zig

const std = @import("std");

export fn smoothstep_unclamped_zig(edge0: f64, edge1: f64, x: f64) f64 {
    if (edge0 == edge1) {
        return std.math.nan(f64);
    }
    const t: f64 = (x - edge0) / (edge1 - edge0);
    return t * t * (3.0 - 2.0 * t);
}
