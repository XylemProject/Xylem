// xylem:job xylem:math.clamp01
// xylem:function clamp01_zig

export fn clamp01_zig(x: f64) f64 {
    if (x < 0.0) { return 0.0; }
    if (x > 1.0) { return 1.0; }
    return x;
}
