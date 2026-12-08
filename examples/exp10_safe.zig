// xylem:job xylem:math.exp10_safe
// xylem:function exp10_safe_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn exp10_safe_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) {
        return std.math.nan(f64);
    }
    const result: f64 = cPow(10.0, x);
    if (!std.math.isFinite(result)) {
        return std.math.nan(f64);
    }
    return result;
}
