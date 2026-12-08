// xylem:job xylem:math.sine_in
// xylem:function sine_in_zig

const std = @import("std");

export fn sine_in_zig(t: f64) f64 {
    return 1.0 - @cos(t * std.math.pi / 2.0);
}
