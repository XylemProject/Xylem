// xylem:job xylem:math.expo_in
// xylem:function expo_in_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn expo_in_zig(t: f64) f64 {
    if (t == 0.0) {
        return 0.0;
    }
    return cPow(2.0, 10.0 * (t - 1.0));
}
