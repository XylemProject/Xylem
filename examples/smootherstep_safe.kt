// xylem:job xylem:math.smootherstep_safe
// xylem:function smootherstep_safe_kt

fun smootherstep_safe_kt(edge0: Double, edge1: Double, x: Double): Double {
    if (!(edge0.isFinite() && edge1.isFinite() && x.isFinite())) {
        return Double.NaN
    }
    if (edge0 == edge1) {
        return Double.NaN
    }
    val t = (x - edge0) / (edge1 - edge0)
    if (t < 0.0) {
        return 0.0
    }
    if (t > 1.0) {
        return 1.0
    }
    return t * t * t * (t * (t * 6 - 15) + 10)
}
