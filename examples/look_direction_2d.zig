// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_zig

const std = @import("std");

export fn look_direction_2d_zig(from_x: f64, from_y: f64, to_x: f64, to_y: f64) f64 {
    return std.math.atan2(to_y - from_y, to_x - from_x);
}
