// xylem:job xylem:math.min3
// xylem:function min3_kt

fun min3_kt(x: Double, y: Double, z: Double): Double {
    val m = if (x <= y) x else y
    return if (m <= z) m else z
}
