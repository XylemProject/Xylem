// xylem:job xylem:math.damp
// xylem:function damp_zig

export fn damp_zig(current: f64, target: f64, rate: f64, dt: f64) f64 {
    return current + (target - current) * (1.0 - @exp(-rate * dt));
}
