// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_kt

fun angle_between_2d_kt(x1: Double, y1: Double, x2: Double, y2: Double): Double =
    kotlin.math.atan2(kotlin.math.abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2)
