// xylem:job xylem:math.pulse
// xylem:function pulse_kt

fun pulse_kt(x: Double, low: Double, high: Double): Int = if (low <= x && x <= high) 1 else 0
