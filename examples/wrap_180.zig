// xylem:job xylem:math.wrap_180
// xylem:function wrap_180_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn wrap_180_zig(d: f64) f64 {
    var r: f64 = cFmod(d, 360.0);
    if (r < 0.0) { r += 360.0; }
    if (r > 180.0) { r -= 360.0; }
    return r;
}
