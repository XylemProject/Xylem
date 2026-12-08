// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_zig

const Vec2 = extern struct { x: f64, y: f64 };

export fn rotate_vector_2d_zig(vx: f64, vy: f64, angle_radians: f64) Vec2 {
    const c = @cos(angle_radians);
    const s = @sin(angle_radians);
    return .{ .x = vx * c - vy * s, .y = vx * s + vy * c };
}
