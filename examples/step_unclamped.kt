// xylem:job xylem:math.step_unclamped
// xylem:function step_unclamped_kt

fun step_unclamped_kt(edge: Double, x: Double, width: Double): Double {
    if (width <= 0.0) {
        return Double.NaN
    }
    return (x - edge) / width + 0.5
}
