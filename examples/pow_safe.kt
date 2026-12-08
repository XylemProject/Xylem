// xylem:job xylem:math.pow_safe
// xylem:function pow_safe_kt

import kotlin.math.*

fun pow_safe_kt(base: Double, exponent: Double): Double {
    // float(exponent).is_integer(): finite and whole.
    if (base < 0.0 && !(exponent.isFinite() && exponent == truncate(exponent))) {
        return 0.0
    }
    return Math.pow(base, exponent)
}
