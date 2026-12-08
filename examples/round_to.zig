// xylem:job xylem:math.round_to
// xylem:function round_to_zig

export fn round_to_zig(x: f64, step: f64) f64 {
    return @floor((x + step / 2.0) / step) * step;
}
