// xylem:job xylem:math.tan_deg
// xylem:function tan_deg_kt

import kotlin.math.*

fun tan_deg_kt(d: Double): Double {
    if (pyMod(d, 180.0) == 90.0) {
        return Double.NaN
    }
    return tan(pyRadians(d))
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

private fun pyRadians(x: Double): Double = x * (PI / 180.0)
