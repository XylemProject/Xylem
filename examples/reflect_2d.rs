// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_rs

#[repr(C)]
pub struct Vec2 {
    pub x: f64,
    pub y: f64,
}

#[no_mangle]
pub extern "C" fn reflect_2d_rs(vx: f64, vy: f64, nx: f64, ny: f64) -> Vec2 {
    let d = vx * nx + vy * ny;
    Vec2 { x: vx - 2.0 * d * nx, y: vy - 2.0 * d * ny }
}
