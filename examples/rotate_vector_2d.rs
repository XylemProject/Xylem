// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_rs

#[repr(C)]
pub struct Vec2 {
    pub x: f64,
    pub y: f64,
}

#[no_mangle]
pub extern "C" fn rotate_vector_2d_rs(vx: f64, vy: f64, angle_radians: f64) -> Vec2 {
    let c = angle_radians.cos();
    let s = angle_radians.sin();
    Vec2 { x: vx * c - vy * s, y: vx * s + vy * c }
}
