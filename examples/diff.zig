// xylem:job xylem:math.diff
// xylem:function diff_zig

export fn diff_zig(x: f64, y: f64) f64 {
    if (x >= y) {
        return x - y;
    }
    return y - x;
}
