// xylem:job xylem:math.inverse_lerp_safe
// xylem:function inverse_lerp_safe_kt

fun inverse_lerp_safe_kt(a: Double, b: Double, x: Double): Double {
    if (!(a.isFinite() && b.isFinite() && x.isFinite())) {
        return Double.NaN
    }
    if (a == b) {
        return Double.NaN
    }
    return (x - a) / (b - a)
}
