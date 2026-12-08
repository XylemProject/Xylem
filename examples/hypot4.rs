// xylem:job xylem:math.hypot4
// xylem:function hypot4_rs

// f64 so float inputs and non-integer results match the Python reference (task 2026-12-08-1240).
// Same operation order as Python; sqrt is correctly rounded in both.
#[no_mangle]
pub extern "C" fn hypot4_rs(a: f64, b: f64, c: f64, d: f64) -> f64 {
    (a * a + b * b + c * c + d * d).sqrt()
}
