// xylem:job xylem:math.degrees
// xylem:function degrees_zig

const std = @import("std");

export fn degrees_zig(r: f64) f64 {
    return r * (180.0 / std.math.pi);
}
