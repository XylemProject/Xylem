// xylem:job xylem:math.hypot4
// xylem:function hypot4_zig

export fn hypot4_zig(a: f64, b: f64, c: f64, d: f64) f64 {
    return @sqrt(a * a + b * b + c * c + d * d);
}
