// xylem:job xylem:math.trunc
// xylem:function trunc_kt

import kotlin.math.*

fun trunc_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    if (x >= 0.0) {
        return pyFloorDiv(x, 1.0)
    }
    return -pyFloorDiv(-x, 1.0)
}

private fun pyFloorDiv(a: Double, b: Double): Double {
    // Python float //, same steps as CPython's float_floor_div.
    val mod = a % b
    var div = (a - mod) / b
    if (mod != 0.0 && ((b < 0.0) != (mod < 0.0))) {
        div -= 1.0
    }
    if (div != 0.0) {
        var fd = floor(div)
        if (div - fd > 0.5) {
            fd += 1.0
        }
        return fd
    }
    return Math.copySign(0.0, a / b)
}
