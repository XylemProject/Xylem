// xylem:job xylem:math.sinc
// xylem:function sinc_zig

const std = @import("std");

export fn sinc_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) { return std.math.nan(f64); }
    if (x == 0.0) { return 1.0; }
    return @sin(x) / x;
}
