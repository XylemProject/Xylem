// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_rs

#[no_mangle]
pub extern "C" fn point_in_aabb_rs(px: f64, py: f64, ax: f64, ay: f64, aw: f64, ah: f64) -> bool {
    ax <= px && px <= ax + aw && ay <= py && py <= ay + ah
}
