// xylem:job xylem:math.ease_in_out
// xylem:function ease_in_out_zig

export fn ease_in_out_zig(t: f64) f64 {
    if (t < 0.5) {
        return 2.0 * t * t;
    }
    return -1.0 + (4.0 - 2.0 * t) * t;
}
