// xylem:job xylem:physics.ray_circle
// xylem:function ray_circle_zig

export fn ray_circle_zig(rx: f64, ry: f64, rdx: f64, rdy: f64, cx: f64, cy: f64, cr: f64) f64 {
    const fx = rx - cx;
    const fy = ry - cy;
    const c = fx * fx + fy * fy - cr * cr;
    if (c <= 0) return 0.0;
    const a = rdx * rdx + rdy * rdy;
    if (a == 0) return -1.0;
    const b = fx * rdx + fy * rdy;
    const disc = b * b - a * c;
    if (disc < 0) return -1.0;
    const t = (-b - @sqrt(disc)) / a;
    if (t < 0) return -1.0;
    return t;
}
