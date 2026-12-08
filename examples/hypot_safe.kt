// xylem:job xylem:math.hypot_safe
// xylem:function hypot_safe_kt

import kotlin.math.*

fun hypot_safe_kt(a: Double, b: Double): Double {
    // None arrives as NaN, so the None check is part of the finite check.
    if (!(a.isFinite() && b.isFinite())) {
        return Double.NaN
    }
    return hypot(a, b)
}
