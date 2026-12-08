// xylem:job xylem:math.smootherstep
// xylem:function smootherstep_zig

export fn smootherstep_zig(edge0: f64, edge1: f64, x: f64) f64 {
    const t: f64 = (x - edge0) / (edge1 - edge0);
    if (t < 0.0) {
        return 0.0;
    }
    if (t > 1.0) {
        return 1.0;
    }
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
}
