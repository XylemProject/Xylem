// xylem:job xylem:math.ceil_to
// xylem:function ceil_to_rs

// f64 so float inputs match the Python reference (task 2026-12-08-1240). `//` is Python's float floor
// division (CPython _float_div_mod). Python raises ZeroDivisionError for step == 0; this returns NaN
// (None at the Rust adapter).
fn py_floordiv(vx: f64, wx: f64) -> f64 {
    if wx == 0.0 {
        return f64::NAN;
    }
    let m = vx % wx;
    let mut div = (vx - m) / wx;
    if m != 0.0 && (wx < 0.0) != (m < 0.0) {
        div -= 1.0;
    }
    if div != 0.0 {
        let mut fl = div.floor();
        if div - fl > 0.5 {
            fl += 1.0;
        }
        fl
    } else {
        0.0_f64.copysign(vx / wx)
    }
}

#[no_mangle]
pub extern "C" fn ceil_to_rs(x: f64, step: f64) -> f64 {
    py_floordiv(x + step - 1.0, step) * step
}
