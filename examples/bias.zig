// xylem:job xylem:math.bias
// xylem:function bias_zig

const std = @import("std");

fn cPow(x: f64, y: f64) f64 {
    return std.math.pow(f64, x, y);
}

export fn bias_zig(x: f64, bias: f64) f64 {
    return cPow(x, @log(bias) / @log(0.5));
}
