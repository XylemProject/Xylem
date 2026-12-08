// xylem:job xylem:math.triangle_wave_safe
// xylem:function triangle_wave_safe_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn triangle_wave_safe_zig(x: f64) f64 {
    var r: f64 = undefined;
    if (!std.math.isFinite(x)) { return std.math.nan(f64); }
    r = cFmod(x, 1.0);
    if (r < 0.0) { r += 1.0; }
    return 1.0 - @abs(2.0 * r - 1.0);
}
