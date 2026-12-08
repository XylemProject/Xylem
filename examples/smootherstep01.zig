// xylem:job xylem:math.smootherstep01
// xylem:function smootherstep01_zig

export fn smootherstep01_zig(t: f64) f64 {
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
}
