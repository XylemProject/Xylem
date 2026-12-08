// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

export fn wrap_value_zig(value: f64, low: f64, high: f64) f64 {
    const span: f64 = high - low;
    if (span == 0.0) {
        return low;
    }
    const offset: f64 = value - low;
    var r: f64 = cFmod(offset, span);
    if ((r < 0.0 and span > 0.0) or (r > 0.0 and span < 0.0)) {
        r += span;
    }
    return low + r;
}
