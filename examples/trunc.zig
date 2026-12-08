// xylem:job xylem:math.trunc
// xylem:function trunc_zig

const std = @import("std");

export fn trunc_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) { return std.math.nan(f64); }
    return @trunc(x);
}
