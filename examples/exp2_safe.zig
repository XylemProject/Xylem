// xylem:job xylem:math.exp2_safe
// xylem:function exp2_safe_zig

const std = @import("std");

export fn exp2_safe_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) {
        return std.math.nan(f64);
    }
    const result: f64 = @exp2(x);
    if (!std.math.isFinite(result)) {
        return std.math.nan(f64);
    }
    return result;
}
