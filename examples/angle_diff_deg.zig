// xylem:job xylem:math.angle_diff_deg
// xylem:function angle_diff_deg_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn angle_diff_deg_zig(a: f64, b: f64) f64 {
    const turn: f64 = 360.0;
    const half: f64 = 180.0;
    var r: f64 = cFmod(b - a + half, turn);
    if (r < 0.0) { r += turn; }
    var d: f64 = r - half;
    if (d == -180.0) {
        d = 180.0;
    }
    return d;
}
