// xylem:job xylem:math.wrap_degrees_safe
// xylem:function wrap_degrees_safe_kt

fun wrap_degrees_safe_kt(d: Double): Double {
    if (!d.isFinite()) {
        return Double.NaN
    }
    return pyMod(d + 180, 360.0) - 180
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
