// xylem:job xylem:math.log10
// xylem:function log10_zig

const std = @import("std");

export fn log10_zig(x: f64) f64 {
    if (x <= 0.0) {
        return std.math.nan(f64);
    }
    return @log10(x);
}
