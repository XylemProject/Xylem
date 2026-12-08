// xylem:job xylem:math.expo_in
// xylem:function expo_in_kt

fun expo_in_kt(t: Double): Double = if (t == 0.0) 0.0 else Math.pow(2.0, 10 * (t - 1))
