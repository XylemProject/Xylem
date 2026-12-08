// xylem:job xylem:math.remap
// xylem:function remap_zig

export fn remap_zig(x: f64, in_min: f64, in_max: f64, out_min: f64, out_max: f64) f64 {
    return (x - in_min) / (in_max - in_min) * (out_max - out_min) + out_min;
}
