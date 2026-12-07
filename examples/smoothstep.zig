// xylem:job xylem:math.smoothstep
// xylem:function smoothstep_zig

export fn smoothstep_zig(edge0: f64, edge1: f64, x: f64) f64 {
    var t = (x - edge0) / (edge1 - edge0);
    if (t < 0) t = 0;
    if (t > 1) t = 1;
    return t * t * (3 - 2 * t);
}
