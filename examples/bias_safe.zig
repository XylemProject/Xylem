// xylem:job xylem:math.bias_safe
// xylem:function bias_safe_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn bias_safe_zig(x: f64, bias: f64) f64 {
    if (!std.math.isFinite(x) or !std.math.isFinite(bias)) {
        return std.math.nan(f64);
    }
    return cPow(x, @log(bias) / @log(0.5));
}
