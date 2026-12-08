// xylem:job xylem:math.sign_or_zero
// xylem:function sign_or_zero_zig

export fn sign_or_zero_zig(x: f64) f64 {
    if (x < 0.0) { return -1.0; }
    if (x > 0.0) { return 1.0; }
    return 0.0;
}
