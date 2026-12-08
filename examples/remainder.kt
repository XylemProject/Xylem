// xylem:job xylem:math.remainder
// xylem:function remainder_kt

fun remainder_kt(x: Double, y: Double): Double {
    if (!(x.isFinite() && y.isFinite()) || y == 0.0) {
        return Double.NaN
    }
    // IEEE 754 remainder, as math.remainder.
    return Math.IEEEremainder(x, y)
}
