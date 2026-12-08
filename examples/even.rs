// xylem:job xylem:math.even
// xylem:function even_rs

// f64 input so non-integers match the Python reference (task 2026-12-08-1240): 2.5 is not even, 4.0 is.
// `x % 2` is Python's float `%`; only its zero test matters here, and fmod is zero exactly when it is.
#[no_mangle]
pub extern "C" fn even_rs(x: f64) -> bool { x % 2.0 == 0.0 }
