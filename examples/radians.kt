// xylem:job xylem:math.radians
// xylem:function radians_kt

import kotlin.math.*

fun radians_kt(d: Double): Double = pyRadians(d)

private fun pyRadians(x: Double): Double = x * (PI / 180.0)
