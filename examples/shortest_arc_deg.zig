// xylem:job xylem:math.shortest_arc_deg
// xylem:function shortest_arc_deg_zig

const std = @import("std");

fn cFmod(x: f64, y: f64) f64 {
    if (y == 0.0 or std.math.isNan(x) or std.math.isNan(y) or std.math.isInf(x)) return std.math.nan(f64);
    if (std.math.isInf(y)) return x;
    return @rem(x, y);
}

fn euclid_mod(x: f64, period: f64) f64 {
    var r: f64 = cFmod(x, period);
    if ((r < 0.0 and period > 0.0) or (r > 0.0 and period < 0.0)) {
        r += period;
    }
    return r;
}

export fn shortest_arc_deg_zig(a: f64, b: f64) f64 {
    const turn: f64 = 360.0;
    var d: f64 = euclid_mod(b - a, turn);
    if (d > 180.0) {
        d -= turn;
    }
    return d;
}
