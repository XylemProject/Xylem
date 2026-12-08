// xylem:job xylem:math.wrap_180
// xylem:function wrap_180_kt

fun wrap_180_kt(d: Double): Double {
    var r = pyMod(d, 360.0)
    if (r > 180.0) {
        r -= 360.0
    }
    return r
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
