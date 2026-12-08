// xylem:job xylem:math.smooth_max
// xylem:function smooth_max_kt

import kotlin.math.*

fun smooth_max_kt(a: Double, b: Double, k: Double): Double {
    if (k <= 0.0) {
        return pyMax(a, b)
    }
    val h = pyMax(k - abs(a - b), 0.0) / k
    return pyMax(a, b) + h * h * k * 0.25
}

private fun pyMax(a: Double, b: Double): Double = if (b > a) b else a
