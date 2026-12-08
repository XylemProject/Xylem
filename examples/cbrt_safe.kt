// xylem:job xylem:math.cbrt_safe
// xylem:function cbrt_safe_kt

import kotlin.math.*

fun cbrt_safe_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    return Math.copySign(Math.pow(abs(x), 1.0 / 3.0), x)
}
