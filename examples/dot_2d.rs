// xylem:job xylem:math.dot_2d
// xylem:function dot_2d_rs

#[no_mangle]
pub extern "C" fn dot_2d_rs(x1: f64, y1: f64, x2: f64, y2: f64) -> f64 {
    x1 * x2 + y1 * y2
}
