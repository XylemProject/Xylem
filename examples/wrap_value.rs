// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_rs

// f64 so float inputs match the Python reference. `offset % span` follows Python's float `%`
// (CPython float_rem): fmod, then shift into the divisor's sign; a zero result takes the divisor's sign.
#[no_mangle]
pub extern "C" fn wrap_value_rs(value: f64, low: f64, high: f64) -> f64 {
    let span = high - low;
    if span == 0.0 {
        return low;
    }
    let offset = value - low;
    let mut r = offset % span;
    if r != 0.0 {
        if (span < 0.0) != (r < 0.0) {
            r += span;
        }
    } else {
        r = 0.0_f64.copysign(span);
    }
    low + r
}
