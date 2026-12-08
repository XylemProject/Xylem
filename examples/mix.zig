// xylem:job xylem:math.mix
// xylem:function mix_zig

export fn mix_zig(a: f64, b: f64, t: f64) f64 {
    return a + (b - a) * t;
}
