// xylem:job xylem:math.inverse_sqrt
// xylem:function inverse_sqrt_zig

export fn inverse_sqrt_zig(x: f64) f64 {
    return 1.0 / @sqrt(x);
}
