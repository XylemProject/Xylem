// xylem:job xylem:math.smoothstep_safe
// xylem:function smoothstep_safe_zig

const std = @import("std");

export fn smoothstep_safe_zig(edge0: f64, edge1: f64, x: f64) f64 {
    if (!std.math.isFinite(edge0) or !std.math.isFinite(edge1) or !std.math.isFinite(x)) {
        return std.math.nan(f64);
    }
    if (edge0 == edge1) {
        return std.math.nan(f64);
    }
    var t: f64 = (x - edge0) / (edge1 - edge0);
    if (t < 0.0) { t = 0.0; }
    if (t > 1.0) { t = 1.0; }
    return t * t * (3.0 - 2.0 * t);
}
