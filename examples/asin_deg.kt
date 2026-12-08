// xylem:job xylem:math.asin_deg
// xylem:function asin_deg_kt

import kotlin.math.*

fun asin_deg_kt(x: Double): Double {
    if (x < -1.0 || x > 1.0) {
        return Double.NaN
    }
    return pyDegrees(asin(x))
}

private fun pyDegrees(x: Double): Double = x * (180.0 / PI)
