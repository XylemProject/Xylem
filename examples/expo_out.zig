// xylem:job xylem:math.expo_out
// xylem:function expo_out_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn expo_out_zig(t: f64) f64 {
    if (t == 1.0) {
        return 1.0;
    }
    return 1.0 - cPow(2.0, -10.0 * t);
}
