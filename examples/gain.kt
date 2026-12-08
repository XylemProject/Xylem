// xylem:job xylem:math.gain
// xylem:function gain_kt

fun gain_kt(x: Double): Double = if (x < 0.5) 0.5 * Math.pow(2 * x, 0.5) else 1 - 0.5 * Math.pow(2 * (1 - x), 0.5)
