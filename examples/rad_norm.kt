// xylem:job xylem:math.rad_norm
// xylem:function rad_norm_kt

import kotlin.math.*

fun rad_norm_kt(r: Double): Double = pyMod(r, 2 * PI)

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
