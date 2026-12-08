// xylem:job xylem:math.saw_wave_safe
// xylem:function saw_wave_safe_kt

import kotlin.math.*

fun saw_wave_safe_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    return x - floor(x)
}
