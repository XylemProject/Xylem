// xylem:job xylem:math.reflect_3d
// xylem:function reflect_3d_zig

const Vec3 = extern struct { x: f64, y: f64, z: f64 };

export fn reflect_3d_zig(vx: f64, vy: f64, vz: f64, nx: f64, ny: f64, nz: f64) Vec3 {
    const d = vx * nx + vy * ny + vz * nz;
    return .{ .x = vx - 2 * d * nx, .y = vy - 2 * d * ny, .z = vz - 2 * d * nz };
}
