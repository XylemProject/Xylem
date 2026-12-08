// xylem:job xylem:math.elastic_in
// xylem:function elastic_in_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn elastic_in_zig(t: f64) f64 {
    if (t == 0.0) {
        return 0.0;
    }
    if (t == 1.0) {
        return 1.0;
    }
    return -cPow(2.0, 10.0 * t - 10.0) * @sqrt(t * 10.0 - 10.75);
}
