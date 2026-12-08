// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_rs

#[no_mangle]
pub extern "C" fn point_in_circle_rs(px: f64, py: f64, cx: f64, cy: f64, cr: f64) -> bool {
    let dx = px - cx;
    let dy = py - cy;
    dx * dx + dy * dy <= cr * cr
}
