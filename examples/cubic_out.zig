// xylem:job xylem:math.cubic_out
// xylem:function cubic_out_zig

export fn cubic_out_zig(t: f64) f64 {
    const u: f64 = 1.0 - t;
    return 1.0 - u * u * u;
}
