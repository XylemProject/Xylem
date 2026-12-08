// xylem:job xylem:math.diff
// xylem:function diff_kt

fun diff_kt(x: Double, y: Double): Double = if (x >= y) x - y else y - x
