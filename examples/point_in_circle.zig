// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_zig

export fn point_in_circle_zig(px: f64, py: f64, cx: f64, cy: f64, cr: f64) bool {
    const dx = px - cx;
    const dy = py - cy;
    return dx * dx + dy * dy <= cr * cr;
}
