// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_kt

// Python's max(a, b) / min(a, b): keep a unless b is strictly greater / smaller.
private fun pyMax(a: Double, b: Double): Double = if (b > a) b else a

private fun pyMin(a: Double, b: Double): Double = if (b < a) b else a

fun circle_aabb_kt(cx: Double, cy: Double, cr: Double, ax: Double, ay: Double, aw: Double, ah: Double): Boolean {
    val nearestX = pyMin(pyMax(cx, ax), ax + aw)
    val nearestY = pyMin(pyMax(cy, ay), ay + ah)
    val dx = cx - nearestX
    val dy = cy - nearestY
    return dx * dx + dy * dy <= cr * cr
}
