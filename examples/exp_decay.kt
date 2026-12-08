// xylem:job xylem:math.exp_decay
// xylem:function exp_decay_kt

import kotlin.math.*

fun exp_decay_kt(value: Double, rate: Double, t: Double): Double = value * exp(-rate * t)
