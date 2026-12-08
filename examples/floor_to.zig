// xylem:job xylem:math.floor_to
// xylem:function floor_to_zig

export fn floor_to_zig(x: f64, step: f64) f64 {
    return @floor(x / step) * step;
}
