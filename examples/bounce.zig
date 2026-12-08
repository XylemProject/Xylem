// xylem:job xylem:math.bounce
// xylem:function bounce_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn bounce_zig(x: f64) f64 {
    var r: f64 = cFmod(x, 2.0);
    if (r < 0.0) { r += 2.0; }
    return 1.0 - @abs(r - 1.0);
}
