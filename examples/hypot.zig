// xylem:job xylem:math.hypot
// xylem:function hypot_zig

export fn hypot_zig(a: f64, b: f64) f64 {
    return @sqrt(a * a + b * b);
}
