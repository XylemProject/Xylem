// xylem:job xylem:math.hash01
// xylem:function hash01_kt

import kotlin.math.*

fun hash01_kt(x: Double): Double = abs(pyMod(x * 0.1031, 1.0))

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
