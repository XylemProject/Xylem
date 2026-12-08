// xylem:job xylem:math.approx_equal
// xylem:function approx_equal_zig
// xylem:returns optional_bool

const std = @import("std");

export fn approx_equal_zig(x: f64, y: f64, eps: f64) i32 {
    if (!std.math.isFinite(x) or !std.math.isFinite(y) or !std.math.isFinite(eps) or eps < 0.0) {
        return -1;
    }
    if (@abs(x - y) <= eps) { return 1; }
    return 0;
}
