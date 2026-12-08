// xylem:job xylem:math.damp_safe
// xylem:function damp_safe_zig

const std = @import("std");

export fn damp_safe_zig(current: f64, target: f64, rate: f64, dt: f64) f64 {
    if (!std.math.isFinite(current) or !std.math.isFinite(target) or !std.math.isFinite(rate) or !std.math.isFinite(dt)) {
        return std.math.nan(f64);
    }
    if (dt <= 0.0) {
        return std.math.nan(f64);
    }
    return current + (target - current) * (1.0 - @exp(-rate * dt));
}
