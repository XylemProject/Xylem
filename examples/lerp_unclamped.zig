// xylem:job xylem:math.lerp_unclamped
// xylem:function lerp_unclamped_zig

export fn lerp_unclamped_zig(a: f64, b: f64, t: f64) f64 {
    return a + (b - a) * t;
}
