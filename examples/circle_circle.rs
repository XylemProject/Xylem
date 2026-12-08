// xylem:job xylem:physics.circle_circle
// xylem:function circle_circle_rs

#[no_mangle]
pub extern "C" fn circle_circle_rs(c1x: f64, c1y: f64, r1: f64, c2x: f64, c2y: f64, r2: f64) -> bool {
    let dx = c2x - c1x;
    let dy = c2y - c1y;
    let reach = r1 + r2;
    dx * dx + dy * dy <= reach * reach
}
