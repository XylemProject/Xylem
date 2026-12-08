// xylem:job xylem:math.length_2d
// xylem:function length_2d_rs

#[no_mangle]
pub extern "C" fn length_2d_rs(x: f64, y: f64) -> f64 {
    (x * x + y * y).sqrt()
}
