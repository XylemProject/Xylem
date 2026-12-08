// xylem:job xylem:math.expo_in_out
// xylem:function expo_in_out_kt

fun expo_in_out_kt(t: Double): Double = if (t == 0.0) 0.0 else if (t == 1.0) 1.0 else if (t < 0.5) 0.5 * Math.pow(2.0, 20 * t - 10) else 1 - 0.5 * Math.pow(2.0, -20 * t + 10)
