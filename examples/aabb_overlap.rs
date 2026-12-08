// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_rs

// f64 so float boxes match the Python reference (task 2026-12-08-1240). Same comparisons, same order.
#[no_mangle]
pub extern "C" fn aabb_overlap_rs(ax: f64, ay: f64, aw: f64, ah: f64, bx: f64, by: f64, bw: f64, bh: f64) -> bool {
    ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by
}
