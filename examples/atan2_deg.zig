// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_zig

const std = @import("std");

export fn atan2_deg_zig(y: f64, x: f64) f64 {
    var r: f64 = std.math.atan2(y, x) * (180.0 / std.math.pi);
    if (r <= -180.0) { r += 360.0; }
    return r;
}
