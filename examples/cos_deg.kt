// xylem:job xylem:math.cos_deg
// xylem:function cos_deg_kt

import kotlin.math.*

fun cos_deg_kt(d: Double): Double = cos(pyRadians(d))

private fun pyRadians(x: Double): Double = x * (PI / 180.0)
