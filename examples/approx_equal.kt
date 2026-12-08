// xylem:job xylem:math.approx_equal
// xylem:function approx_equal_kt
// xylem:returns optional_bool

import kotlin.math.*

fun approx_equal_kt(x: Double, y: Double, eps: Double): Int {
    if (!(x.isFinite() && y.isFinite() && eps.isFinite()) || eps < 0.0) {
        return -1
    }
    return if (abs(x - y) <= eps) 1 else 0
}
