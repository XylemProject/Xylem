// xylem:job xylem:math.sin_deg
// xylem:function sin_deg_kt

import kotlin.math.*

fun sin_deg_kt(d: Double): Double = sin(pyRadians(d))

private fun pyRadians(x: Double): Double = x * (PI / 180.0)
