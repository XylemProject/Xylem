// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_kt

fun normalize_2d_kt(x: Double, y: Double): Pair<Double, Double> {
    val length = kotlin.math.sqrt(x * x + y * y)
    if (length == 0.0) {
        return Pair(0.0, 0.0)
    }
    return Pair(x / length, y / length)
}
