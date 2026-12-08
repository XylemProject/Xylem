// xylem:job xylem:math.wrap_positive
// xylem:function wrap_positive_kt

fun wrap_positive_kt(x: Double, period: Double): Double = pyMod(x, period)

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
