// xylem:job xylem:math.bias
// xylem:function bias_kt

import kotlin.math.*

fun bias_kt(x: Double, bias: Double): Double = Math.pow(x, ln(bias) / ln(0.5))
