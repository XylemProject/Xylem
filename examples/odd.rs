// xylem:job xylem:math.odd
// xylem:function odd_rs

// f64 input so non-integers match the Python reference (task 2026-12-08-1240): 2.5 is odd (non-zero
// remainder), as in Python. `x % 2` is Python's float `%`; only its zero test matters, and fmod is zero
// exactly when it is. NaN and +-inf give a NaN remainder, which is "odd" in Python too.
#[no_mangle]
pub extern "C" fn odd_rs(x: f64) -> bool { x % 2.0 != 0.0 }
