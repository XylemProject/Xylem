// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_kt

fun point_in_circle_kt(px: Double, py: Double, cx: Double, cy: Double, cr: Double): Boolean {
    val dx = px - cx
    val dy = py - cy
    return dx * dx + dy * dy <= cr * cr
}
