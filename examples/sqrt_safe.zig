// xylem:job xylem:math.sqrt_safe
// xylem:function sqrt_safe_zig

const std = @import("std");

export fn sqrt_safe_zig(x: f64) f64 {
    if (x < 0.0) { return std.math.nan(f64); }
    return @sqrt(x);
}
