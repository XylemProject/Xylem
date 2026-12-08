// xylem:job xylem:math.chebyshev_safe
// xylem:function chebyshev_safe_kt

import kotlin.math.*

fun chebyshev_safe_kt(x1: Double, y1: Double, x2: Double, y2: Double): Double {
    // None arrives as NaN, so the None check is part of the finite check.
    if (!(x1.isFinite() && y1.isFinite() && x2.isFinite() && y2.isFinite())) {
        return Double.NaN
    }
    return pyMax(abs(x2 - x1), abs(y2 - y1))
}

private fun pyMax(a: Double, b: Double): Double = if (b > a) b else a
