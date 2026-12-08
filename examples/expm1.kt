// xylem:job xylem:math.expm1
// xylem:function expm1_kt

fun expm1_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    return Math.expm1(x)
}
