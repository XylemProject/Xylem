// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_kt

fun rotate_vector_2d_kt(vx: Double, vy: Double, angle_radians: Double): Pair<Double, Double> {
    val c = kotlin.math.cos(angle_radians)
    val s = kotlin.math.sin(angle_radians)
    return Pair(vx * c - vy * s, vx * s + vy * c)
}
