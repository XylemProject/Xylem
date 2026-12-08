// xylem:job xylem:math.gain_safe
// xylem:function gain_safe_zig

const std = @import("std");

export fn gain_safe_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) {
        return std.math.nan(f64);
    }
    if (x < 0.5) {
        return 0.5 * @sqrt(2.0 * x);
    }
    return 1.0 - 0.5 * @sqrt(2.0 * (1.0 - x));
}
