// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_kt

fun wrap_value_kt(value: Double, low: Double, high: Double): Double {
    val span = high - low
    if (span == 0.0) {
        return low
    }
    val offset = value - low
    return low + pyMod(offset, span)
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
