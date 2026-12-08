// xylem:job xylem:math.log
// xylem:function log_kt

import kotlin.math.*

fun log_kt(x: Double): Double {
    if (x <= 0.0) {
        return Double.NaN
    }
    return ln(x)
}
