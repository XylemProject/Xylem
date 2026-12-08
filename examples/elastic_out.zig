// xylem:job xylem:math.elastic_out
// xylem:function elastic_out_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn elastic_out_zig(t: f64) f64 {
    if (t == 0.0) {
        return 0.0;
    }
    if (t == 1.0) {
        return 1.0;
    }
    return cPow(2.0, -10.0 * t) * @sqrt(t * 10.0 - 0.75) + 1.0;
}
