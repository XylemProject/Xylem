// xylem:job xylem:math.exp_decay_safe
// xylem:function exp_decay_safe_zig

const std = @import("std");

export fn exp_decay_safe_zig(value: f64, rate: f64, t: f64) f64 {
    if (!std.math.isFinite(value) or !std.math.isFinite(rate) or !std.math.isFinite(t)) {
        return std.math.nan(f64);
    }
    if (t < 0.0) {
        return std.math.nan(f64);
    }
    return value * @exp(-rate * t);
}
