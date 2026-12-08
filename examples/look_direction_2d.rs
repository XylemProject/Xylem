// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_rs

#[no_mangle]
pub extern "C" fn look_direction_2d_rs(from_x: f64, from_y: f64, to_x: f64, to_y: f64) -> f64 {
    (to_y - from_y).atan2(to_x - from_x)
}
