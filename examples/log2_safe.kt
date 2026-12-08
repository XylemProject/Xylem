// xylem:job xylem:math.log2_safe
// xylem:function log2_safe_kt

import kotlin.math.*

fun log2_safe_kt(x: Double): Double {
    if (!x.isFinite() || x <= 0.0) {
        return Double.NaN
    }
    return log2(x)
}
