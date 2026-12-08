// xylem:job xylem:math.approach
// xylem:function approach_zig

export fn approach_zig(current: f64, target: f64, step_in: f64) f64 {
    var step = step_in;
    if (step < 0.0) {
        step = -step;
    }
    if (current < target) {
        const next_value: f64 = current + step;
        if (next_value > target) {
            return target;
        }
        return next_value;
    }
    {
        const next_value: f64 = current - step;
        if (next_value < target) {
            return target;
        }
        return next_value;
    }
}
