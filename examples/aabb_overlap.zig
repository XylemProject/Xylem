// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_zig

export fn aabb_overlap_zig(ax: f64, ay: f64, aw: f64, ah: f64, bx: f64, by: f64, bw: f64, bh: f64) bool {
    return (ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by);
}
