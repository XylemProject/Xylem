// xylem:job xylem:math.acos_deg
// xylem:function acos_deg_zig

const std = @import("std");

export fn acos_deg_zig(x: f64) f64 {
    if (x < -1.0 or x > 1.0) { return std.math.nan(f64); }
    return std.math.acos(x) * (180.0 / std.math.pi);
}
