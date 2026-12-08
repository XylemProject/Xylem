// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_kt

fun reflect_2d_kt(vx: Double, vy: Double, nx: Double, ny: Double): Pair<Double, Double> {
    val d = vx * nx + vy * ny
    return Pair(vx - 2.0 * d * nx, vy - 2.0 * d * ny)
}
