// xylem:job xylem:math.project_2d
// xylem:function project_2d_kt

fun project_2d_kt(vx: Double, vy: Double, ox: Double, oy: Double): Pair<Double, Double> {
    val denom = ox * ox + oy * oy
    if (denom == 0.0) {
        return Pair(0.0, 0.0)
    }
    val scale = (vx * ox + vy * oy) / denom
    return Pair(scale * ox, scale * oy)
}
