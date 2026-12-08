// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_kt

fun normalize_3d_kt(x: Double, y: Double, z: Double): Triple<Double, Double, Double> {
    val length = kotlin.math.sqrt(x * x + y * y + z * z)
    if (length == 0.0) {
        return Triple(0.0, 0.0, 0.0)
    }
    return Triple(x / length, y / length, z / length)
}
