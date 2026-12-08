// xylem:job xylem:math.inverse_lerp
// xylem:function inverse_lerp_zig

export fn inverse_lerp_zig(a: f64, b: f64, x: f64) f64 {
    return (x - a) / (b - a);
}
