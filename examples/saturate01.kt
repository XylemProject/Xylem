// xylem:job xylem:math.saturate01
// xylem:function saturate01_kt

fun saturate01_kt(x: Double): Double = pyMin(1.0, pyMax(0.0, x))

private fun pyMax(a: Double, b: Double): Double = if (b > a) b else a

private fun pyMin(a: Double, b: Double): Double = if (b < a) b else a
