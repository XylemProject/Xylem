// xylem:job xylem:math.cross_3d
// xylem:function cross_3d_kt

fun cross_3d_kt(x1: Double, y1: Double, z1: Double, x2: Double, y2: Double, z2: Double): Triple<Double, Double, Double> =
    Triple(y1 * z2 - z1 * y2, z1 * x2 - x1 * z2, x1 * y2 - y1 * x2)
