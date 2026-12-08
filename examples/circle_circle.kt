// xylem:job xylem:physics.circle_circle
// xylem:function circle_circle_kt

fun circle_circle_kt(c1x: Double, c1y: Double, r1: Double, c2x: Double, c2y: Double, r2: Double): Boolean {
    val dx = c2x - c1x
    val dy = c2y - c1y
    val reach = r1 + r2
    return dx * dx + dy * dy <= reach * reach
}
