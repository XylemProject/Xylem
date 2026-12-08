// xylem:job xylem:math.square_wave_safe
// xylem:function square_wave_safe_kt

fun square_wave_safe_kt(x: Double): Double {
    // Python returns int 1/0 or None; a Double 1.0/0.0/NaN decodes to exactly that.
    if (!x.isFinite()) {
        return Double.NaN
    }
    return if (pyMod(x, 2.0) < 1.0) 1.0 else 0.0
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
