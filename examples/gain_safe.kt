// xylem:job xylem:math.gain_safe
// xylem:function gain_safe_kt

fun gain_safe_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    return if (x < 0.5) 0.5 * Math.pow(2 * x, 0.5) else 1 - 0.5 * Math.pow(2 * (1 - x), 0.5)
}
