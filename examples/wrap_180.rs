// xylem:job xylem:math.wrap_180
// xylem:function wrap_180_rs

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
pub extern "C" fn wrap_180_rs(d: f64) -> f64 {
    let mut r = py_mod(d, 360.0);
    if r > 180.0 {
        r -= 360.0;
    }
    r
}
