// xylem:job xylem:math.clamp_angle
// xylem:function clamp_angle_rs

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
pub extern "C" fn clamp_angle_rs(a: f64, lo: f64, hi: f64) -> f64 {
    let span = py_mod(hi - lo, 360.0);
    let off = py_mod(a - lo, 360.0);
    if off <= span {
        return py_mod(lo + off, 360.0);
    }
    if off - span <= 360.0 - off {
        return py_mod(hi, 360.0);
    }
    py_mod(lo, 360.0)
}
