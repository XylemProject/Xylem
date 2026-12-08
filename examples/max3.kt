// xylem:job xylem:math.max3
// xylem:function max3_kt

fun max3_kt(x: Double, y: Double, z: Double): Double {
    val m = if (x >= y) x else y
    return if (m >= z) m else z
}
