// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_rs

#[repr(C)]
pub struct Vec2 {
    pub x: f64,
    pub y: f64,
}

#[no_mangle]
pub extern "C" fn normalize_2d_rs(x: f64, y: f64) -> Vec2 {
    let length = (x * x + y * y).sqrt();
    if length == 0.0 {
        return Vec2 { x: 0.0, y: 0.0 };
    }
    Vec2 { x: x / length, y: y / length }
}
