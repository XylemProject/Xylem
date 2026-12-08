// xylem:job xylem:math.log
// xylem:function log_zig

const std = @import("std");

export fn log_zig(x: f64) f64 {
    if (x <= 0.0) {
        return std.math.nan(f64);
    }
    return @log(x);
}
