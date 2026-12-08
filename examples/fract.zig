// xylem:job xylem:math.fract
// xylem:function fract_zig

export fn fract_zig(x: f64) f64 {
    return x - @floor(x);
}
