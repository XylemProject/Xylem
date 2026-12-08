// xylem:job xylem:math.quad_in_out
// xylem:function quad_in_out_kt

fun quad_in_out_kt(t: Double): Double = if (t < 0.5) 2 * t * t else -1 + (4 - 2 * t) * t
