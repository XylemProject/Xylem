// xylem:job xylem:math.dot_3d
// xylem:function dot_3d_rs

#[no_mangle]
pub extern "C" fn dot_3d_rs(x1: f64, y1: f64, z1: f64, x2: f64, y2: f64, z2: f64) -> f64 {
    x1 * x2 + y1 * y2 + z1 * z2
}
