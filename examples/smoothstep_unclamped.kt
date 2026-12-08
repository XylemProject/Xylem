// xylem:job xylem:math.smoothstep_unclamped
// xylem:function smoothstep_unclamped_kt

fun smoothstep_unclamped_kt(edge0: Double, edge1: Double, x: Double): Double {
    if (edge0 == edge1) {
        return Double.NaN
    }
    val t = (x - edge0) / (edge1 - edge0)
    return t * t * (3 - 2 * t)
}
