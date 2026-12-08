// xylem:job xylem:math.expo_in_out
// xylem:function expo_in_out_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn expo_in_out_zig(t: f64) f64 {
    if (t == 0.0) {
        return 0.0;
    }
    if (t == 1.0) {
        return 1.0;
    }
    if (t < 0.5) {
        return 0.5 * cPow(2.0, 20.0 * t - 10.0);
    }
    return 1.0 - 0.5 * cPow(2.0, -20.0 * t + 10.0);
}
