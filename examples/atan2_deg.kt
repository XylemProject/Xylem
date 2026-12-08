// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_kt

import kotlin.math.*

fun atan2_deg_kt(y: Double, x: Double): Double {
    var r = pyDegrees(atan2(y, x))
    if (r <= -180.0) {
        r += 360.0
    }
    return r
}

private fun pyDegrees(x: Double): Double = x * (180.0 / PI)
