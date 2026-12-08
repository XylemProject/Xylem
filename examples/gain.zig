// xylem:job xylem:math.gain
// xylem:function gain_zig

export fn gain_zig(x: f64) f64 {
    if (x < 0.5) {
        return 0.5 * @sqrt(2.0 * x);
    }
    return 1.0 - 0.5 * @sqrt(2.0 * (1.0 - x));
}
