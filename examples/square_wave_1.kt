// xylem:job xylem:math.square_wave_1
// xylem:function square_wave_1_kt

fun square_wave_1_kt(x: Double): Int = if (pyMod(x, 1.0) < 0.5) 1 else 0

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
