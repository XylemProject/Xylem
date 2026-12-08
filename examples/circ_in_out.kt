// xylem:job xylem:math.circ_in_out
// xylem:function circ_in_out_kt

fun circ_in_out_kt(t: Double): Double = if (t < 0.5) 0.5 * (1 - Math.pow(1 - 2 * t, 0.5)) else 0.5 * (Math.pow(2 * t - 1, 0.5) + 1)
