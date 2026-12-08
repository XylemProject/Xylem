// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_kt

fun aabb_overlap_kt(ax: Double, ay: Double, aw: Double, ah: Double, bx: Double, by: Double, bw: Double, bh: Double): Boolean = ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by
