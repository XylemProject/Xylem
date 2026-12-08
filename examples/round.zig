// xylem:job xylem:math.round
// xylem:function round_zig

export fn round_zig(x: f64) f64 {
    return @floor(x + 0.5);
}
