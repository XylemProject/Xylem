// xylem:job xylem:math.step
// xylem:function step_zig

export fn step_zig(edge: f64, x: f64) f64 {
    return if ((x < edge)) 0.0 else 1.0;
}
