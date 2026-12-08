// xylem:job xylem:math.angle_diff
// xylem:function angle_diff_kt

import kotlin.math.*

fun angle_diff_kt(a: Double, b: Double): Double = pyMod(b - a + PI, 2 * PI) - PI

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
