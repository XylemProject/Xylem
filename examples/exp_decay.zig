// xylem:job xylem:math.exp_decay
// xylem:function exp_decay_zig

export fn exp_decay_zig(value: f64, rate: f64, t: f64) f64 {
    return value * @exp(-rate * t);
}
