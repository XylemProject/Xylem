// xylem:job xylem:math.manhattan_safe
// xylem:function manhattan_safe_kt

import kotlin.math.*

fun manhattan_safe_kt(x1: Double, y1: Double, x2: Double, y2: Double): Double {
    // None arrives as NaN, so the None check is part of the finite check.
    if (!(x1.isFinite() && y1.isFinite() && x2.isFinite() && y2.isFinite())) {
        return Double.NaN
    }
    return abs(x2 - x1) + abs(y2 - y1)
}
