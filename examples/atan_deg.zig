// xylem:job xylem:math.atan_deg
// xylem:function atan_deg_zig

const std = @import("std");

export fn atan_deg_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) { return std.math.nan(f64); }
    return std.math.atan(x) * (180.0 / std.math.pi);
}
