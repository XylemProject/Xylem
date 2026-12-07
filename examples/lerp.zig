// xylem:job xylem:math.lerp
// xylem:function lerp_zig

export fn lerp_zig(start: f64, end: f64, t: f64) f64 {
    return start + (end - start) * t;
}
