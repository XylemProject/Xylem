// xylem:job xylem:math.shortest_arc_deg
// xylem:function shortest_arc_deg_rs

// f64 so float inputs match the Python reference (task 2026-12-08-1240). `%` is Python's float `%`.

// CPython float_rem: fmod, then shift into the divisor's sign; a zero result takes the divisor's sign.
fn py_mod(x: f64, y: f64) -> f64 {
    let mut r = x % y;
    if r != 0.0 {
        if (y < 0.0) != (r < 0.0) {
            r += y;
        }
    } else {
        r = 0.0_f64.copysign(y);
    }
    r
}

#[no_mangle]
pub extern "C" fn shortest_arc_deg_rs(a: f64, b: f64) -> f64 {
    let mut d = py_mod(b - a, 360.0);
    if d > 180.0 {
        d -= 360.0;
    }
    d
}
