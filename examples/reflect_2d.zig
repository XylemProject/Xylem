// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_zig

const Vec2 = extern struct { x: f64, y: f64 };

export fn reflect_2d_zig(vx: f64, vy: f64, nx: f64, ny: f64) Vec2 {
    const d = vx * nx + vy * ny;
    return .{ .x = vx - 2 * d * nx, .y = vy - 2 * d * ny };
}
