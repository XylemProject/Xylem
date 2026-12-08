// xylem:job xylem:math.remap_unclamped
// xylem:function remap_unclamped_kt

fun remap_unclamped_kt(x: Double, inMin: Double, inMax: Double, outMin: Double, outMax: Double): Double {
    if (inMin == inMax) {
        return Double.NaN
    }
    return outMin + (outMax - outMin) * (x - inMin) / (inMax - inMin)
}
