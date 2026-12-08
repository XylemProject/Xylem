// xylem:job xylem:math.asin_deg
// xylem:function asin_deg_zig

const std = @import("std");

export fn asin_deg_zig(x: f64) f64 {
    if (x < -1.0 or x > 1.0) { return std.math.nan(f64); }
    return std.math.asin(x) * (180.0 / std.math.pi);
}
