// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_rs

#[no_mangle]
pub extern "C" fn angle_between_2d_rs(x1: f64, y1: f64, x2: f64, y2: f64) -> f64 {
    (x1 * y2 - y1 * x2).abs().atan2(x1 * x2 + y1 * y2)
}
