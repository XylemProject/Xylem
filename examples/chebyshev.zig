// xylem:job xylem:math.chebyshev
// xylem:function chebyshev_zig

export fn chebyshev_zig(x1: f64, y1: f64, x2: f64, y2: f64) f64 {
    const dx: f64 = @abs(x2 - x1);
    const dy: f64 = @abs(y2 - y1);
    return if (dx > dy) dx else dy;
}
