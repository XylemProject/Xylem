// xylem:job xylem:math.smootherstep01
// xylem:function smootherstep01_kt

fun smootherstep01_kt(t: Double): Double = t * t * t * (t * (t * 6 - 15) + 10)
