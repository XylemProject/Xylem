// xylem:job xylem:math.even
// xylem:function even_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn even_zig(x: f64) bool {
    var r: f64 = cFmod(x, 2.0);
    if (r < 0.0) {
        r += 2.0;
    }
    return (r == 0.0);
}
