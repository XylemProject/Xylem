// xylem:job xylem:math.deg_lerp_safe
// xylem:function deg_lerp_safe_kt

fun deg_lerp_safe_kt(a: Double, b: Double, t: Double): Double {
    if (!(a.isFinite() && b.isFinite() && t.isFinite())) {
        return Double.NaN
    }
    val d = pyMod(b - a + 180, 360.0) - 180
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
