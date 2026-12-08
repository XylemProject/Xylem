// xylem:job xylem:math.min3
// xylem:function min3_zig

export fn min3_zig(x: f64, y: f64, z: f64) f64 {
    const m: f64 = if ((x <= y)) x else y;
    return if ((m <= z)) m else z;
}
