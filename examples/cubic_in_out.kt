// xylem:job xylem:math.cubic_in_out
// xylem:function cubic_in_out_kt

fun cubic_in_out_kt(t: Double): Double = if (t < 0.5) 4 * t * t * t else 1 - 4 * Math.pow(1 - t, 3.0)
