// xylem:job xylem:math.dist
// xylem:function dist_zig

const std = @import("std");

export fn dist_zig(x1: f64, y1: f64, x2: f64, y2: f64) f64 {
    return std.math.hypot(x2 - x1, y2 - y1);
}
