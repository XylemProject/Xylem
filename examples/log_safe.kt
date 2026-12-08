// xylem:job xylem:math.log_safe
// xylem:function log_safe_kt

import kotlin.math.*

fun log_safe_kt(x: Double): Double {
    if (!x.isFinite() || x <= 0.0) {
        return Double.NaN
    }
    return ln(x)
}
