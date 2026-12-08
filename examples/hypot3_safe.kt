// xylem:job xylem:math.hypot3_safe
// xylem:function hypot3_safe_kt

import kotlin.math.*

fun hypot3_safe_kt(a: Double, b: Double, c: Double): Double {
    // None arrives as NaN, so the None check is part of the finite check.
    if (!(a.isFinite() && b.isFinite() && c.isFinite())) {
        return Double.NaN
    }
    return sqrt(a * a + b * b + c * c)
}
