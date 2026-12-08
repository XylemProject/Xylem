// xylem:job xylem:math.remap
// xylem:function remap_rs

// f64 so float inputs and fractional results match the Python reference (task 2026-12-08-1240). Same
// operation order as Python. Python raises ZeroDivisionError when in_max == in_min; this returns NaN
// (None at the Rust adapter).
#[no_mangle]
pub extern "C" fn remap_rs(x: f64, in_min: f64, in_max: f64, out_min: f64, out_max: f64) -> f64 {
    if in_max == in_min {
        return f64::NAN;
    }
    (x - in_min) / (in_max - in_min) * (out_max - out_min) + out_min
}
