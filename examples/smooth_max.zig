// xylem:job xylem:math.smooth_max
// xylem:function smooth_max_zig

const std = @import("std");

fn cFmax(a: f64, b: f64) f64 {
    if (std.math.isNan(a)) return b;
    if (std.math.isNan(b)) return a;
    return if (a > b) a else b;
}

export fn smooth_max_zig(a: f64, b: f64, k: f64) f64 {
    if (k <= 0.0) {
        return cFmax(a, b);
    }
    const h: f64 = cFmax(k - @abs(a - b), 0.0) / k;
    return cFmax(a, b) + h * h * k * 0.25;
}
