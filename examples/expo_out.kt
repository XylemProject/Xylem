// xylem:job xylem:math.expo_out
// xylem:function expo_out_kt

fun expo_out_kt(t: Double): Double = if (t == 1.0) 1.0 else 1 - Math.pow(2.0, -10 * t)
