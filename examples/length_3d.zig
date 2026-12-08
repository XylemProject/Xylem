// xylem:job xylem:math.length_3d
// xylem:function length_3d_zig

export fn length_3d_zig(x: f64, y: f64, z: f64) f64 {
    return @sqrt(x * x + y * y + z * z);
}
