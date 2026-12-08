// xylem:job xylem:math.damp_safe
// xylem:function damp_safe_kt

import kotlin.math.*

fun damp_safe_kt(current: Double, target: Double, rate: Double, dt: Double): Double {
    if (!(current.isFinite() && target.isFinite() && rate.isFinite() && dt.isFinite())) {
        return Double.NaN
    }
    if (dt <= 0.0) {
        return Double.NaN
    }
    return current + (target - current) * (1 - exp(-rate * dt))
}
