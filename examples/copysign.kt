// xylem:job xylem:math.copysign
// xylem:function copysign_kt

import kotlin.math.*

fun copysign_kt(x: Double, y: Double): Double {
    if (!(x.isFinite() && y.isFinite())) {
        return Double.NaN
    }
    if (y < 0.0) {
        return -abs(x)
    }
    return abs(x)
}
