// xylem:job xylem:math.sin_deg
// xylem:function sin_deg_zig

const std = @import("std");

export fn sin_deg_zig(d: f64) f64 {
    return @sin(d * (std.math.pi / 180.0));
}
