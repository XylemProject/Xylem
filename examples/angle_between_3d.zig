// xylem:job xylem:math.angle_between_3d
// xylem:function angle_between_3d_zig

const std = @import("std");

export fn angle_between_3d_zig(x1: f64, y1: f64, z1: f64, x2: f64, y2: f64, z2: f64) f64 {
    const cx = y1 * z2 - z1 * y2;
    const cy = z1 * x2 - x1 * z2;
    const cz = x1 * y2 - y1 * x2;
    return std.math.atan2(@sqrt(cx * cx + cy * cy + cz * cz), x1 * x2 + y1 * y2 + z1 * z2);
}
