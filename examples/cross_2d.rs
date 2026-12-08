// xylem:job xylem:math.cross_2d
// xylem:function cross_2d_rs

#[no_mangle]
pub extern "C" fn cross_2d_rs(x1: f64, y1: f64, x2: f64, y2: f64) -> f64 {
    x1 * y2 - y1 * x2
}
