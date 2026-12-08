// xylem:job xylem:math.smoothstep_safe
// xylem:function smoothstep_safe_kt

fun smoothstep_safe_kt(edge0: Double, edge1: Double, x: Double): Double {
    if (!(edge0.isFinite() && edge1.isFinite() && x.isFinite())) {
        return Double.NaN
    }
    if (edge0 == edge1) {
        return Double.NaN
    }
    var t = (x - edge0) / (edge1 - edge0)
    if (t < 0.0) {
        t = 0.0
    }
    if (t > 1.0) {
        t = 1.0
    }
    return t * t * (3 - 2 * t)
}
