// xylem:job xylem:math.pingpong
// xylem:function pingpong_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn pingpong_zig(x: f64, length: f64) f64 {
    const period: f64 = 2.0 * length;
    var r: f64 = cFmod(x, period);
    if ((r < 0.0 and period > 0.0) or (r > 0.0 and period < 0.0)) {
        r += period;
    }
    return @abs(r - length);
}
