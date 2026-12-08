// xylem:job xylem:math.angle_between_3d
// xylem:function angle_between_3d_kt

fun angle_between_3d_kt(x1: Double, y1: Double, z1: Double, x2: Double, y2: Double, z2: Double): Double {
    val cx = y1 * z2 - z1 * y2
    val cy = z1 * x2 - x1 * z2
    val cz = x1 * y2 - y1 * x2
    return kotlin.math.atan2(kotlin.math.sqrt(cx * cx + cy * cy + cz * cz), x1 * x2 + y1 * y2 + z1 * z2)
}
