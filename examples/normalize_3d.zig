// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_zig

const Vec3 = extern struct { x: f64, y: f64, z: f64 };

export fn normalize_3d_zig(x: f64, y: f64, z: f64) Vec3 {
    const length = @sqrt(x * x + y * y + z * z);
    if (length == 0) {
        return .{ .x = 0.0, .y = 0.0, .z = 0.0 };
    }
    return .{ .x = x / length, .y = y / length, .z = z / length };
}
