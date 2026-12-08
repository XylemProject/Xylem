// xylem:job xylem:math.hypot_deg
// xylem:function hypot_deg_zig

const std = @import("std");

export fn hypot_deg_zig(a: f64, b: f64) f64 {
    const rad2deg: f64 = 180.0 / 3.14159265358979323846;
    const h: f64 = std.math.hypot(a, b);
    if (h == 0.0) {
        return std.math.nan(f64);
    }
    return std.math.asin(a / h) * rad2deg;
}
