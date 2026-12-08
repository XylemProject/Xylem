// xylem:job xylem:math.snap
// xylem:function snap_zig

export fn snap_zig(x: f64, step: f64) f64 {
    return @floor((x + step / 2.0) / step) * step;
}
