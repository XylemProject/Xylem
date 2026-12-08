// xylem:job xylem:math.log10_safe
// xylem:function log10_safe_kt

import kotlin.math.*

fun log10_safe_kt(x: Double): Double {
    if (!x.isFinite() || x <= 0.0) {
        return Double.NaN
    }
    return log10(x)
}
