// xylem:job xylem:math.min_value
// xylem:function min_rs

// f64 so float inputs match the Python reference (task 2026-12-08-1502). Same comparison as Python, not f64::min:
// any comparison with NaN is false, so a NaN left gives right and a NaN right gives NaN (f64::min would drop the
// NaN on either side). Equal values (0.0 vs -0.0) give right.

#[no_mangle]
pub extern "C" fn min_rs(left: f64, right: f64) -> f64 {
    if left < right {
        return left;
    }
    right
}
