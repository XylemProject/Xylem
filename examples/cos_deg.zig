// xylem:job xylem:math.cos_deg
// xylem:function cos_deg_zig

const std = @import("std");

export fn cos_deg_zig(d: f64) f64 {
    return @cos(d * (std.math.pi / 180.0));
}
