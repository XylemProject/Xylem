// xylem:job xylem:math.project_3d
// xylem:function project_3d_zig

const Vec3 = extern struct { x: f64, y: f64, z: f64 };

export fn project_3d_zig(vx: f64, vy: f64, vz: f64, ox: f64, oy: f64, oz: f64) Vec3 {
    const denom = ox * ox + oy * oy + oz * oz;
    if (denom == 0) {
        return .{ .x = 0.0, .y = 0.0, .z = 0.0 };
    }
    const scale = (vx * ox + vy * oy + vz * oz) / denom;
    return .{ .x = scale * ox, .y = scale * oy, .z = scale * oz };
}
