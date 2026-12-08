// xylem:job xylem:math.pulse
// xylem:function pulse_zig

export fn pulse_zig(x: f64, low: f64, high: f64) f64 {
    return if ((low <= x and x <= high)) 1.0 else 0.0;
}
