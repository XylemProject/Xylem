// xylem:job xylem:math.degrees
// xylem:function degrees_kt

import kotlin.math.*

fun degrees_kt(r: Double): Double = pyDegrees(r)

private fun pyDegrees(x: Double): Double = x * (180.0 / PI)
