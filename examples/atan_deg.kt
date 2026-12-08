// xylem:job xylem:math.atan_deg
// xylem:function atan_deg_kt

import kotlin.math.*

fun atan_deg_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    return pyDegrees(atan(x))
}

private fun pyDegrees(x: Double): Double = x * (180.0 / PI)
