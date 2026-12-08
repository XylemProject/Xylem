// xylem:job xylem:math.pow_safe
// xylem:function pow_safe_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn pow_safe_zig(base: f64, exponent: f64) f64 {
    if (base < 0.0 and exponent != @floor(exponent)) {
        return 0.0;
    }
    return cPow(base, exponent);
}
