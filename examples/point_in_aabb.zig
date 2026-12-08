// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_zig

export fn point_in_aabb_zig(px: f64, py: f64, ax: f64, ay: f64, aw: f64, ah: f64) bool {
    return ax <= px and px <= ax + aw and ay <= py and py <= ay + ah;
}
