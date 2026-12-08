// xylem:job xylem:math.deadzone
// xylem:function deadzone_zig

export fn deadzone_zig(value: f64, threshold_in: f64) f64 {
    var threshold = threshold_in;
    if (threshold < 0.0) {
        threshold = -threshold;
    }
    if (value < 0.0) {
        if (-value <= threshold) {
            return 0.0;
        }
        return value;
    }
    if (value <= threshold) {
        return 0.0;
    }
    return value;
}
