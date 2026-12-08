// xylem:job xylem:math.hermite
// xylem:function hermite_zig

export fn hermite_zig(t: f64) f64 {
    return t * t * (3.0 - 2.0 * t);
}
