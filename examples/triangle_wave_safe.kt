// xylem:job xylem:math.triangle_wave_safe
// xylem:function triangle_wave_safe_kt

import kotlin.math.*

fun triangle_wave_safe_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    return 1 - abs(2 * pyMod(x, 1.0) - 1)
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
