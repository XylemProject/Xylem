// xylem:job xylem:math.radians
// xylem:function radians_zig

const std = @import("std");

export fn radians_zig(d: f64) f64 {
    return d * (std.math.pi / 180.0);
}
