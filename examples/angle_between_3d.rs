// xylem:job xylem:math.angle_between_3d
// xylem:function angle_between_3d_rs

#[no_mangle]
pub extern "C" fn angle_between_3d_rs(x1: f64, y1: f64, z1: f64, x2: f64, y2: f64, z2: f64) -> f64 {
    let cx = y1 * z2 - z1 * y2;
    let cy = z1 * x2 - x1 * z2;
    let cz = x1 * y2 - y1 * x2;
    (cx * cx + cy * cy + cz * cz).sqrt().atan2(x1 * x2 + y1 * y2 + z1 * z2)
}
