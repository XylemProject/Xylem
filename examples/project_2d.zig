// xylem:job xylem:math.project_2d
// xylem:function project_2d_zig

const Vec2 = extern struct { x: f64, y: f64 };

export fn project_2d_zig(vx: f64, vy: f64, ox: f64, oy: f64) Vec2 {
    const denom = ox * ox + oy * oy;
    if (denom == 0) {
        return .{ .x = 0.0, .y = 0.0 };
    }
    const scale = (vx * ox + vy * oy) / denom;
    return .{ .x = scale * ox, .y = scale * oy };
}
