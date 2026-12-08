// xylem:job xylem:math.sinc
// xylem:function sinc_kt

import kotlin.math.*

fun sinc_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    if (x == 0.0) {
        return 1.0
    }
    return sin(x) / x
}
