// xylem:job xylem:math.sine_in_out
// xylem:function sine_in_out_zig

const std = @import("std");

export fn sine_in_out_zig(t: f64) f64 {
    return 0.5 * (1.0 - @cos(std.math.pi * t));
}
