// xylem:job xylem:math.ceil_to
// xylem:function ceil_to_zig

export fn ceil_to_zig(x: f64, step: f64) f64 {
    return @floor((x + step - 1.0) / step) * step;
}
