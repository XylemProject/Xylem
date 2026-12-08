// xylem:job xylem:math.mod
// xylem:function mod_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn mod_zig(x: f64, y: f64) f64 {
    var r: f64 = cFmod(x, y);
    if ((r < 0.0 and y > 0.0) or (r > 0.0 and y < 0.0)) {
        r += y;
    }
    return r;
}
