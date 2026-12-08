// xylem:job xylem:math.max3
// xylem:function max3_zig

export fn max3_zig(x: f64, y: f64, z: f64) f64 {
    const m: f64 = if ((x >= y)) x else y;
    return if ((m >= z)) m else z;
}
