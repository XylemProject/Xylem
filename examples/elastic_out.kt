// xylem:job xylem:math.elastic_out
// xylem:function elastic_out_kt

fun elastic_out_kt(t: Double): Double = if (t == 0.0) 0.0 else if (t == 1.0) 1.0 else Math.pow(2.0, -10 * t) * Math.pow(t * 10 - 0.75, 0.5) + 1
