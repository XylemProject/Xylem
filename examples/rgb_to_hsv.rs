// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_rs

#[repr(C)]
pub struct Hsv {
    pub h: f64,
    pub s: f64,
    pub v: f64,
}

// Python float modulo: remainder, then shift into the sign of the divisor.
fn py_mod(a: f64, b: f64) -> f64 {
    let mut m = a % b;
    if m != 0.0 && ((b < 0.0) != (m < 0.0)) {
        m += b;
    }
    m
}

#[no_mangle]
pub extern "C" fn rgb_to_hsv_rs(r: f64, g: f64, b: f64) -> Hsv {
    // Python max()/min() keep the first of equal values; for floats that only
    // matters for -0.0 vs 0.0, which is compared equal below either way.
    let high = r.max(g).max(b);
    let low = r.min(g).min(b);
    if high == low {
        return Hsv { h: 0.0, s: 0.0, v: high };
    }
    let d = high - low;
    let s = d / high;
    let h = if high == r {
        py_mod((g - b) / d, 6.0)
    } else if high == g {
        (b - r) / d + 2.0
    } else {
        (r - g) / d + 4.0
    };
    Hsv { h: h / 6.0, s, v: high }
}
