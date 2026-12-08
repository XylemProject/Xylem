// xylem:job xylem:math.fade
// xylem:function fade_zig

export fn fade_zig(t: f64) f64 {
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
}
