// xylem:job xylem:math.lerp_angle
// xylem:function lerp_angle_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

fn euclid_mod(x: f64, period: f64) f64 {
    var r: f64 = cFmod(x, period);
    if ((r < 0.0 and period > 0.0) or (r > 0.0 and period < 0.0)) {
        r += period;
    }
    return r;
}

export fn lerp_angle_zig(a: f64, b: f64, t: f64) f64 {
    const pi: f64 = 3.14159265358979323846;
    const tau: f64 = 2.0 * pi;
    const d: f64 = euclid_mod(b - a + pi, tau) - pi;
    return a + d * t;
}
