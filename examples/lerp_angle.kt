// xylem:job xylem:math.lerp_angle
// xylem:function lerp_angle_kt

import kotlin.math.*

fun lerp_angle_kt(a: Double, b: Double, t: Double): Double {
    val d = pyMod(b - a + PI, 2 * PI) - PI
    return a + d * t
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
