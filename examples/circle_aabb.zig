// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_zig

export fn circle_aabb_zig(cx: f64, cy: f64, cr: f64, ax: f64, ay: f64, aw: f64, ah: f64) bool {
    // Python min(max(c, a), a + w): max keeps the first unless the second is larger,
    // min keeps the first unless the second is smaller.
    var nearest_x = cx;
    if (ax > nearest_x) nearest_x = ax;
    if (ax + aw < nearest_x) nearest_x = ax + aw;
    var nearest_y = cy;
    if (ay > nearest_y) nearest_y = ay;
    if (ay + ah < nearest_y) nearest_y = ay + ah;
    const dx = cx - nearest_x;
    const dy = cy - nearest_y;
    return dx * dx + dy * dy <= cr * cr;
}
