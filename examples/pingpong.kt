// xylem:job xylem:math.pingpong
// xylem:function pingpong_kt

import kotlin.math.*

fun pingpong_kt(x: Double, length: Double): Double = abs(pyMod(x, 2 * length) - length)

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
