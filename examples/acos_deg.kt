// xylem:job xylem:math.acos_deg
// xylem:function acos_deg_kt

import kotlin.math.*

fun acos_deg_kt(x: Double): Double {
    if (x < -1.0 || x > 1.0) {
        return Double.NaN
    }
    return pyDegrees(acos(x))
}

private fun pyDegrees(x: Double): Double = x * (180.0 / PI)
