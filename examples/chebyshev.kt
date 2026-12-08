// xylem:job xylem:math.chebyshev
// xylem:function chebyshev_kt

import kotlin.math.*

fun chebyshev_kt(x1: Double, y1: Double, x2: Double, y2: Double): Double = pyMax(abs(x2 - x1), abs(y2 - y1))

private fun pyMax(a: Double, b: Double): Double = if (b > a) b else a
