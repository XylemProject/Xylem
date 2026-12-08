// xylem:job xylem:math.log2
// xylem:function log2_kt

import kotlin.math.*

fun log2_kt(x: Double): Double {
    if (x <= 0.0) {
        return Double.NaN
    }
    return log2(x)
}
