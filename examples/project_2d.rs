// xylem:job xylem:math.project_2d
// xylem:function project_2d_rs

#[repr(C)]
pub struct Vec2 {
    pub x: f64,
    pub y: f64,
}

#[no_mangle]
pub extern "C" fn project_2d_rs(vx: f64, vy: f64, ox: f64, oy: f64) -> Vec2 {
    let denom = ox * ox + oy * oy;
    if denom == 0.0 {
        return Vec2 { x: 0.0, y: 0.0 };
    }
    let scale = (vx * ox + vy * oy) / denom;
    Vec2 { x: scale * ox, y: scale * oy }
}
