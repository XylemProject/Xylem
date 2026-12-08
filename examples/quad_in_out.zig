// xylem:job xylem:math.quad_in_out
// xylem:function quad_in_out_zig

export fn quad_in_out_zig(t: f64) f64 {
    if (t < 0.5) {
        return 2.0 * t * t;
    }
    return -1.0 + (4.0 - 2.0 * t) * t;
}
