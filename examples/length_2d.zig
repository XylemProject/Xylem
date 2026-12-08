// xylem:job xylem:math.length_2d
// xylem:function length_2d_zig

export fn length_2d_zig(x: f64, y: f64) f64 {
    return @sqrt(x * x + y * y);
}
