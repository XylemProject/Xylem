// xylem:job xylem:math.clamp_angle_safe
// xylem:function clamp_angle_safe_zig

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

export fn clamp_angle_safe_zig(a: f64, lo: f64, hi: f64) f64 {
    if (!std.math.isFinite(a) or !std.math.isFinite(lo) or !std.math.isFinite(hi)) {
        return std.math.nan(f64);
    }
    const turn: f64 = 360.0;
    const span: f64 = euclid_mod(hi - lo, turn);
    const off: f64 = euclid_mod(a - lo, turn);
    if (off <= span) {
        return euclid_mod(lo + off, turn);
    }
    if (off - span <= turn - off) {
        return euclid_mod(hi, turn);
    }
    return euclid_mod(lo, turn);
}
