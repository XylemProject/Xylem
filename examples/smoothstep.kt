// xylem:job xylem:math.smoothstep
// xylem:function smoothstep_kt

fun smoothstep_kt(edge0: Double, edge1: Double, x: Double): Double {
    var t = (x - edge0) / (edge1 - edge0)
    if (t < 0.0) {
        t = 0.0
    }
    if (t > 1.0) {
        t = 1.0
    }
    return t * t * (3 - 2 * t)
}
