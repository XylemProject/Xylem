// xylem:job xylem:math.angle_lerp_deg
// xylem:function angle_lerp_deg_zig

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

export fn angle_lerp_deg_zig(a: f64, b: f64, t: f64) f64 {
    const turn: f64 = 360.0;
    const half: f64 = 180.0;
    const diff: f64 = euclid_mod(b - a + half, turn) - half;
    return euclid_mod(a + diff * t, turn);
}
