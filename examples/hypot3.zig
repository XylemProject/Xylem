// xylem:job xylem:math.hypot3
// xylem:function hypot3_zig

export fn hypot3_zig(a: f64, b: f64, c: f64) f64 {
    return @sqrt(a * a + b * b + c * c);
}
