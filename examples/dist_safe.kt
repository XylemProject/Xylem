// xylem:job xylem:math.dist_safe
// xylem:function dist_safe_kt

import kotlin.math.*

fun dist_safe_kt(x1: Double, y1: Double, x2: Double, y2: Double): Double {
    // None arrives as NaN, so the None check is part of the finite check.
    if (!(x1.isFinite() && y1.isFinite() && x2.isFinite() && y2.isFinite())) {
        return Double.NaN
    }
    return hypot(x2 - x1, y2 - y1)
}
