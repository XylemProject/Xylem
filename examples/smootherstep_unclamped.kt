// xylem:job xylem:math.smootherstep_unclamped
// xylem:function smootherstep_unclamped_kt

fun smootherstep_unclamped_kt(edge0: Double, edge1: Double, x: Double): Double {
    if (edge0 == edge1) {
        return Double.NaN
    }
    val t = (x - edge0) / (edge1 - edge0)
    return t * t * t * (t * (t * 6 - 15) + 10)
}
