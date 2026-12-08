// xylem:job xylem:math.deg_norm
// xylem:function deg_norm_kt

fun deg_norm_kt(d: Double): Double = pyMod(d, 360.0)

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
