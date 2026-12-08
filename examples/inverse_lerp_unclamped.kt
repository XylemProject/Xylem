// xylem:job xylem:math.inverse_lerp_unclamped
// xylem:function inverse_lerp_unclamped_kt

fun inverse_lerp_unclamped_kt(a: Double, b: Double, x: Double): Double {
    if (a == b) {
        return Double.NaN
    }
    return (x - a) / (b - a)
}
