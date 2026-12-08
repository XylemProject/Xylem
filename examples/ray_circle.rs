// xylem:job xylem:physics.ray_circle
// xylem:function ray_circle_rs

#[no_mangle]
pub extern "C" fn ray_circle_rs(rx: f64, ry: f64, rdx: f64, rdy: f64, cx: f64, cy: f64, cr: f64) -> f64 {
    let fx = rx - cx;
    let fy = ry - cy;
    let c = fx * fx + fy * fy - cr * cr;
    if c <= 0.0 {
        return 0.0;
    }
    let a = rdx * rdx + rdy * rdy;
    if a == 0.0 {
        return -1.0;
    }
    let b = fx * rdx + fy * rdy;
    let disc = b * b - a * c;
    if disc < 0.0 {
        return -1.0;
    }
    let t = (-b - disc.sqrt()) / a;
    if t < 0.0 {
        return -1.0;
    }
    t
}
