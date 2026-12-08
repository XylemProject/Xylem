// xylem:job xylem:math.map_range
// xylem:function map_range_kt

fun map_range_kt(value: Double, inMin: Double, inMax: Double, outMin: Double, outMax: Double): Double {
    if (inMax == inMin) {
        return outMin
    }
    val t = (value - inMin) / (inMax - inMin)
    return outMin + (outMax - outMin) * t
}
