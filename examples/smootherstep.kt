// xylem:job xylem:math.smootherstep
// xylem:function smootherstep_kt

fun smootherstep_kt(edge0: Double, edge1: Double, x: Double): Double {
    val t = (x - edge0) / (edge1 - edge0)
    return if (0.0 <= t && t <= 1.0) t * t * t * (t * (t * 6 - 15) + 10) else if (t < 0.0) 0.0 else 1.0
}
