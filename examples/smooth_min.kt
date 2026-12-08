// xylem:job xylem:math.smooth_min
// xylem:function smooth_min_kt

import kotlin.math.*

fun smooth_min_kt(a: Double, b: Double, k: Double): Double {
    if (k <= 0.0) {
        return pyMin(a, b)
    }
    val h = pyMax(k - abs(a - b), 0.0) / k
    return pyMin(a, b) - h * h * k * 0.25
}

private fun pyMax(a: Double, b: Double): Double = if (b > a) b else a

private fun pyMin(a: Double, b: Double): Double = if (b < a) b else a
