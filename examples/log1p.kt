// xylem:job xylem:math.log1p
// xylem:function log1p_kt

fun log1p_kt(x: Double): Double {
    if (!x.isFinite() || x <= -1.0) {
        return Double.NaN
    }
    return Math.log1p(x)
}
