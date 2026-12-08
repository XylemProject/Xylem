// xylem:job xylem:math.square
// xylem:function square_rs

// f64 so float inputs match the Python reference (task 2026-12-08-1502). No i32 overflow any more; integer
// inputs are exact while the square stays below 2**53.

#[no_mangle]
pub extern "C" fn square_rs(value: f64) -> f64 {
    value * value
}
