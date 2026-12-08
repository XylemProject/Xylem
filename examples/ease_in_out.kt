// xylem:job xylem:math.ease_in_out
// xylem:function ease_in_out_kt

fun ease_in_out_kt(t: Double): Double = if (t < 0.5) 2 * t * t else -1 + (4 - 2 * t) * t
