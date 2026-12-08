// xylem:job xylem:math.sine_out
// xylem:function sine_out_zig

const std = @import("std");

export fn sine_out_zig(t: f64) f64 {
    return @sin(t * std.math.pi / 2.0);
}
