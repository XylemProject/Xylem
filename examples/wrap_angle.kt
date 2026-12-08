// xylem:job xylem:math.wrap_angle
// xylem:function wrap_angle_kt

import kotlin.math.*

fun wrap_angle_kt(a: Double): Double = pyMod(a + PI, 2 * PI) - PI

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
