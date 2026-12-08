// xylem:job xylem:math.sign
// xylem:function sign_rs

// f64 so float inputs match the Python reference (task 2026-12-08-1502). Returns -1.0 / 0.0 / 1.0; the Rust
// adapter turns these into the ints -1 / 0 / 1 that Python returns. Same comparisons as Python, not f64::signum:
// -0.0 and NaN both give 0 (signum gives -1.0 and NaN).

#[no_mangle]
pub extern "C" fn sign_rs(value: f64) -> f64 {
    if value < 0.0 {
        return -1.0;
    }
    if value > 0.0 {
        return 1.0;
    }
    0.0
}
