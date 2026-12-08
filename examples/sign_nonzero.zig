// xylem:job xylem:math.sign_nonzero
// xylem:function sign_nonzero_zig

export fn sign_nonzero_zig(x: f64) f64 {
    if (x > 0.0) { return 1.0; }
    if (x < 0.0) { return -1.0; }
    return 0.0;
}
