// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_zig

const std = @import("std");

export fn angle_between_2d_zig(x1: f64, y1: f64, x2: f64, y2: f64) f64 {
    return std.math.atan2(@abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2);
}
