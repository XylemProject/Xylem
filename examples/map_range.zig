// xylem:job xylem:math.map_range
// xylem:function map_range_zig

export fn map_range_zig(value: f64, in_min: f64, in_max: f64, out_min: f64, out_max: f64) f64 {
    if (in_max == in_min) {
        return out_min;
    }
    const t: f64 = (value - in_min) / (in_max - in_min);
    return out_min + (out_max - out_min) * t;
}
