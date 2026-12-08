// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_zig

const Vec2 = extern struct { x: f64, y: f64 };

export fn normalize_2d_zig(x: f64, y: f64) Vec2 {
    const length = @sqrt(x * x + y * y);
    if (length == 0) {
        return .{ .x = 0.0, .y = 0.0 };
    }
    return .{ .x = x / length, .y = y / length };
}
