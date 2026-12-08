// xylem:job xylem:math.back_out
// xylem:function back_out_zig

export fn back_out_zig(t: f64) f64 {
    const u: f64 = t - 1.0;
    return 1.0 + u * u * (2.70158 * u + 1.70158);
}
