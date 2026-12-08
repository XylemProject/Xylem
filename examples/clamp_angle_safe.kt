// xylem:job xylem:math.clamp_angle_safe
// xylem:function clamp_angle_safe_kt

fun clamp_angle_safe_kt(a: Double, lo: Double, hi: Double): Double {
    if (!(a.isFinite() && lo.isFinite() && hi.isFinite())) {
        return Double.NaN
    }
    val span = pyMod(hi - lo, 360.0)
    val off = pyMod(a - lo, 360.0)
    if (off <= span) {
        return pyMod(lo + off, 360.0)
    }
    if (off - span <= 360 - off) {
        return pyMod(hi, 360.0)
    }
    return pyMod(lo, 360.0)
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
