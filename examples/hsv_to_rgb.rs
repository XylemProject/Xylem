// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_rs

#[repr(C)]
pub struct Rgb {
    pub r: f64,
    pub g: f64,
    pub b: f64,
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
pub extern "C" fn hsv_to_rgb_rs(h: f64, s: f64, v: f64) -> Rgb {
    if s == 0.0 {
        return Rgb { r: v, g: v, b: v };
    }
    let h = py_mod(h, 1.0) * 6.0;
    let i = h.floor();
    let f = h - i;
    let p = v * (1.0 - s);
    let q = v * (1.0 - s * f);
    let t = v * (1.0 - s * (1.0 - f));
    if i == 0.0 {
        return Rgb { r: v, g: t, b: p };
    }
    if i == 1.0 {
        return Rgb { r: q, g: v, b: p };
    }
    if i == 2.0 {
        return Rgb { r: p, g: v, b: t };
    }
    if i == 3.0 {
        return Rgb { r: p, g: q, b: v };
    }
    if i == 4.0 {
        return Rgb { r: t, g: p, b: v };
    }
    Rgb { r: v, g: p, b: q }
}
