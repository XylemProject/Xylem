// xylem:job xylem:math.hypot_deg
// xylem:function hypot_deg_kt

import kotlin.math.*

fun hypot_deg_kt(a: Double, b: Double): Double {
    val h = hypot(a, b)
    if (h == 0.0) {
        return Double.NaN
    }
    return pyDegrees(asin(a / h))
}

private fun pyDegrees(x: Double): Double = x * (180.0 / PI)
