// xylem:job xylem:math.sqrt_safe
// xylem:function sqrt_safe_kt

import kotlin.math.*

fun sqrt_safe_kt(x: Double): Double {
    if (x < 0.0) {
        return Double.NaN
    }
    return sqrt(x)
}
