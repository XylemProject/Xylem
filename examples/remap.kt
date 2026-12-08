// xylem:job xylem:math.remap
// xylem:function remap_kt

fun remap_kt(x: Double, inMin: Double, inMax: Double, outMin: Double, outMax: Double): Double = (x - inMin) / (inMax - inMin) * (outMax - outMin) + outMin
