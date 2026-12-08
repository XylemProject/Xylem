// xylem:job xylem:math.damp
// xylem:function damp_kt

import kotlin.math.*

fun damp_kt(current: Double, target: Double, rate: Double, dt: Double): Double = current + (target - current) * (1 - exp(-rate * dt))
