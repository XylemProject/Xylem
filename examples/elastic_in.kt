// xylem:job xylem:math.elastic_in
// xylem:function elastic_in_kt

fun elastic_in_kt(t: Double): Double = if (t == 0.0) 0.0 else if (t == 1.0) 1.0 else -(Math.pow(2.0, 10 * t - 10)) * Math.pow(t * 10 - 10.75, 0.5)
