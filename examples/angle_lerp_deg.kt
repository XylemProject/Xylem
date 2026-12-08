// xylem:job xylem:math.angle_lerp_deg
// xylem:function angle_lerp_deg_kt

fun angle_lerp_deg_kt(a: Double, b: Double, t: Double): Double {
    val diff = pyMod(b - a + 180, 360.0) - 180
    return pyMod(a + diff * t, 360.0)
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
