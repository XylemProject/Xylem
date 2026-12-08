// xylem:job xylem:physics.circle_circle
// xylem:function circle_circle_zig

export fn circle_circle_zig(c1x: f64, c1y: f64, r1: f64, c2x: f64, c2y: f64, r2: f64) bool {
    const dx = c2x - c1x;
    const dy = c2y - c1y;
    const reach = r1 + r2;
    return dx * dx + dy * dy <= reach * reach;
}
