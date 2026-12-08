// xylem:job xylem:math.cbrt
// xylem:function cbrt_kt

import kotlin.math.*

fun cbrt_kt(x: Double): Double = Math.copySign(Math.pow(abs(x), 1.0 / 3.0), x)
