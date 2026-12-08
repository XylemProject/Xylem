// xylem:job xylem:util.clamp
// xylem:function clamp_rs

// f64 so float inputs match the Python reference (task 2026-12-08-1502). Same comparisons as Python, not
// f64::clamp (which panics when minimum > maximum or either bound is NaN): a NaN value comes back as NaN, a NaN
// bound is ignored, and minimum > maximum gives minimum when value < minimum, else maximum.

#[no_mangle]
pub extern "C" fn clamp_rs(value: f64, minimum: f64, maximum: f64) -> f64 {
    if value < minimum {
        return minimum;
    }
    if value > maximum {
        return maximum;
    }
    value
}
