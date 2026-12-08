// xylem:job xylem:math.smoothstep01
// xylem:function smoothstep01_zig

export fn smoothstep01_zig(t: f64) f64 {
    return t * t * (3.0 - 2.0 * t);
}
