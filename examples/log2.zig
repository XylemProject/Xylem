// xylem:job xylem:math.log2
// xylem:function log2_zig

const std = @import("std");

export fn log2_zig(x: f64) f64 {
    if (x <= 0.0) {
        return std.math.nan(f64);
    }
    return @log2(x);
}
