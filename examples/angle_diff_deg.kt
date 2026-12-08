// xylem:job xylem:math.angle_diff_deg
// xylem:function angle_diff_deg_kt

fun angle_diff_deg_kt(a: Double, b: Double): Double {
    var d = pyMod(b - a + 180, 360.0) - 180
    if (d == -180.0) {
        d = 180.0
    }
    return d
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
