// xylem:job xylem:math.clamp01
// xylem:function clamp01_kt

fun clamp01_kt(x: Double): Double = if (x < 0.0) 0.0 else if (x > 1.0) 1.0 else x
