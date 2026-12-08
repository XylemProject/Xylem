// xylem:job xylem:math.cross_2d
// xylem:function cross_2d_zig

export fn cross_2d_zig(x1: f64, y1: f64, x2: f64, y2: f64) f64 {
    return x1 * y2 - y1 * x2;
}
