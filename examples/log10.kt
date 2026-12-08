// xylem:job xylem:math.log10
// xylem:function log10_kt

import kotlin.math.*

fun log10_kt(x: Double): Double {
    if (x <= 0.0) {
        return Double.NaN
    }
    return log10(x)
}
