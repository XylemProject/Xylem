// xylem:job xylem:math.angle_diff
// xylem:function angle_diff_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn angle_diff_zig(a: f64, b: f64) f64 {
    const pi: f64 = 3.14159265358979323846;
    const tau: f64 = 2.0 * pi;
    var r: f64 = cFmod(b - a + pi, tau);
    if (r < 0.0) { r += tau; }
    return r - pi;
}
