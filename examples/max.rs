// xylem:job xylem:math.max_value
// xylem:function max_rs

// f64 so float inputs match the Python reference (task 2026-12-08-1502). Same comparison as Python, not f64::max:
// any comparison with NaN is false, so a NaN left gives right and a NaN right gives NaN (f64::max would drop the
// NaN on either side). Equal values (0.0 vs -0.0) give right.

#[no_mangle]
pub extern "C" fn max_rs(left: f64, right: f64) -> f64 {
    if left > right {
        return left;
    }
    right
}
