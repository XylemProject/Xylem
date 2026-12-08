// xylem:job xylem:math.manhattan
// xylem:function manhattan_zig

export fn manhattan_zig(x1: f64, y1: f64, x2: f64, y2: f64) f64 {
    return @abs(x2 - x1) + @abs(y2 - y1);
}
