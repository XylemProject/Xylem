// xylem:job xylem:math.cubic_in_out
// xylem:function cubic_in_out_zig

export fn cubic_in_out_zig(t: f64) f64 {
    if (t < 0.5) {
        return 4.0 * t * t * t;
    }
    {
        const u: f64 = 1.0 - t;
        return 1.0 - 4.0 * u * u * u;
    }
}
