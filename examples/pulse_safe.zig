// xylem:job xylem:math.pulse_safe
// xylem:function pulse_safe_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn pulse_safe_zig(x: f64, duty: f64) f64 {
    if (!std.math.isFinite(x) or !std.math.isFinite(duty)) {
        return std.math.nan(f64);
    }
    if (duty <= 0.0 or duty >= 1.0) {
        return std.math.nan(f64);
    }
    var r: f64 = cFmod(x, 1.0);
    if (r < 0.0) { r += 1.0; }
    return if (r < duty) 1.0 else 0.0;
}
