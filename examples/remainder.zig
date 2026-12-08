// xylem:job xylem:math.remainder
// xylem:function remainder_zig

const std = @import("std");

fn cRemainder(x: f64, y: f64) f64 {
    if (std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x) or y == 0.0) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    const ay = @abs(y);
    var m = @abs(x);
    if (ay <= std.math.floatMax(f64) / 2.0) m = @rem(m, 2.0 * ay);
    var odd = false;
    if (m >= ay) {
        m -= ay;
        odd = true;
    }
    if (2.0 * m > ay or (2.0 * m == ay and odd)) m -= ay;
    return if (x < 0.0) -m else m;
}

export fn remainder_zig(x: f64, y: f64) f64 {
    if (!std.math.isFinite(x) or !std.math.isFinite(y) or y == 0.0) { return std.math.nan(f64); }
    return cRemainder(x, y);
}
