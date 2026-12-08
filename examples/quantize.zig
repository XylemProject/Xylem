// xylem:job xylem:math.quantize
// xylem:function quantize_zig

export fn quantize_zig(x: f64, step: f64) f64 {
    return @floor(x / step) * step;
}
