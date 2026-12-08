// xylem:job xylem:math.wrap_pi
// xylem:function wrap_pi_kt

import kotlin.math.*

fun wrap_pi_kt(a: Double): Double {
    var r = pyMod(a, 2 * PI)
    if (r > PI) {
        r -= 2 * PI
    }
    return r
}

private fun pyMod(a: Double, b: Double): Double {
    // Python float %: fmod, then shift into the divisor's sign (CPython float_rem).
    var mod = a % b
    if (mod != 0.0) {
        if ((b < 0.0) != (mod < 0.0)) {
            mod += b
        }
    } else {
        mod = Math.copySign(0.0, b)
    }
    return mod
}
