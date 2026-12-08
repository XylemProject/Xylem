// xylem:job xylem:math.length_squared_3d
// xylem:function length_squared_3d_rs

#[no_mangle]
pub extern "C" fn length_squared_3d_rs(x: f64, y: f64, z: f64) -> f64 {
    x * x + y * y + z * z
}
