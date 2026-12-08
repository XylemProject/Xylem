// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_rs

// f64 so float inputs and fractional angles match the Python reference (task 2026-12-08-1240).
// math.degrees is CPython's `radToDeg * x` with radToDeg = 180.0 / pi.
const RAD_TO_DEG: f64 = 180.0 / std::f64::consts::PI;

#[no_mangle]
pub extern "C" fn atan2_deg_rs(y: f64, x: f64) -> f64 {
    let mut r = y.atan2(x) * RAD_TO_DEG;
    if r <= -180.0 {
        r += 360.0;
    }
    r
}
