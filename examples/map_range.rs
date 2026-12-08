// xylem:job xylem:math.map_range
// xylem:function map_range_rs

// f64 so float inputs and fractional results match the Python reference (task 2026-12-08-1240).
#[no_mangle]
pub extern "C" fn map_range_rs(value: f64, in_min: f64, in_max: f64, out_min: f64, out_max: f64) -> f64 {
    if in_max == in_min {
        return out_min;
    }
    let t = (value - in_min) / (in_max - in_min);
    out_min + (out_max - out_min) * t
}
