// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_kt

fun point_in_aabb_kt(px: Double, py: Double, ax: Double, ay: Double, aw: Double, ah: Double): Boolean =
    ax <= px && px <= ax + aw && ay <= py && py <= ay + ah
