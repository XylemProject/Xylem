// xylem:job xylem:math.abs_value
// xylem:function abs_rs

// f64 so float inputs match the Python reference (task 2026-12-08-1502). Same comparison as Python, not f64::abs:
// -0.0 is not < 0 so it comes back as -0.0 (as in Python), and NaN comes back as NaN.

#[no_mangle]
pub extern "C" fn abs_rs(value: f64) -> f64 {
    if value < 0.0 {
        return -value;
    }
    value
}
