// xylem:job xylem:math.saturate01
// xylem:function saturate01_zig

export fn saturate01_zig(x: f64) f64 {
    if (x < 0.0) { return 0.0; }
    if (x > 1.0) { return 1.0; }
    return x;
}
