// xylem:job xylem:math.ease_out
// xylem:function ease_out_zig

export fn ease_out_zig(t: f64) f64 {
    return t * (2.0 - t);
}
