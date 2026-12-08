// xylem:job xylem:math.median3
// xylem:function median3_zig

export fn median3_zig(x_in: f64, y_in: f64, z_in: f64) f64 {
    var x = x_in;
    var y = y_in;
    var z = z_in;
    var t: f64 = undefined;
    if (x > y) { t = x; x = y; y = t; }
    if (y > z) { t = y; y = z; z = t; }
    if (x > y) { t = x; x = y; y = t; }
    return y;
}
