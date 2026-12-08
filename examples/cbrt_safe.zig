// xylem:job xylem:math.cbrt_safe
// xylem:function cbrt_safe_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn cbrt_safe_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) {
        return std.math.nan(f64);
    }
    return std.math.copysign(cPow(@abs(x), 1.0 / 3.0), x);
}
