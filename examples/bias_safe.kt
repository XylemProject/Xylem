// xylem:job xylem:math.bias_safe
// xylem:function bias_safe_kt

import kotlin.math.*

fun bias_safe_kt(x: Double, bias: Double): Double {
    if (!(x.isFinite() && bias.isFinite())) {
        return Double.NaN
    }
    return Math.pow(x, ln(bias) / ln(0.5))
}
