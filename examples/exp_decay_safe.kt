// xylem:job xylem:math.exp_decay_safe
// xylem:function exp_decay_safe_kt

import kotlin.math.*

fun exp_decay_safe_kt(value: Double, rate: Double, t: Double): Double {
    if (!(value.isFinite() && rate.isFinite() && t.isFinite())) {
        return Double.NaN
    }
    if (t < 0.0) {
        return Double.NaN
    }
    return value * exp(-rate * t)
}
