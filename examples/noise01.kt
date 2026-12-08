// xylem:job xylem:math.noise01
// xylem:function noise01_kt

import kotlin.math.*

fun noise01_kt(x: Double): Double = abs(pyMod(x * 12.9898, 1.0))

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
