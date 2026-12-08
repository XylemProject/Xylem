// xylem:job xylem:math.chebyshev_safe
// xylem:function chebyshev_safe_zig

const std = @import("std");

fn cFmax(a: f64, b: f64) f64 {
    if (std.math.isNan(a)) return b;
    if (std.math.isNan(b)) return a;
    return if (a > b) a else b;
}

export fn chebyshev_safe_zig(x1: f64, y1: f64, x2: f64, y2: f64) f64 {
    if (!std.math.isFinite(x1) or !std.math.isFinite(y1) or !std.math.isFinite(x2) or !std.math.isFinite(y2)) {
        return std.math.nan(f64);
    }
    return cFmax(@abs(x2 - x1), @abs(y2 - y1));
}
