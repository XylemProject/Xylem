// xylem:job xylem:math.in_range
// xylem:function in_range_zig

export fn in_range_zig(x: f64, low: f64, high: f64) bool {
    return (low <= x and x <= high);
}
