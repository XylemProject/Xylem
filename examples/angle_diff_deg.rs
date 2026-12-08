// xylem:job xylem:math.angle_diff_deg
// xylem:function angle_diff_deg_rs

// f64 so float inputs match the Python reference (task 2026-12-08-1240). `%` is Python's float `%`.

// CPython float_rem: fmod, then shift into the divisor's sign; a zero result takes the divisor's sign.
fn py_mod(x: f64, y: f64) -> f64 {
    let mut r = x % y;
    if r != 0.0 {
        if (y < 0.0) != (r < 0.0) {
            r += y;
        }
    } else {
        r = 0.0_f64.copysign(y);
    }
    r
}

#[no_mangle]
pub extern "C" fn angle_diff_deg_rs(a: f64, b: f64) -> f64 {
    let mut d = py_mod(b - a + 180.0, 360.0) - 180.0;
    if d == -180.0 {
        d = 180.0;
    }
    d
}
