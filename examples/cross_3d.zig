// xylem:job xylem:math.cross_3d
// xylem:function cross_3d_zig

const Vec3 = extern struct { x: f64, y: f64, z: f64 };

export fn cross_3d_zig(x1: f64, y1: f64, z1: f64, x2: f64, y2: f64, z2: f64) Vec3 {
    return .{ .x = y1 * z2 - z1 * y2, .y = z1 * x2 - x1 * z2, .z = x1 * y2 - y1 * x2 };
}
