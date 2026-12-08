// xylem:job xylem:math.remap_safe
// xylem:function remap_safe_kt

fun remap_safe_kt(x: Double, inMin: Double, inMax: Double, outMin: Double, outMax: Double): Double {
    if (!(x.isFinite() && inMin.isFinite() && inMax.isFinite() && outMin.isFinite() && outMax.isFinite())) {
        return Double.NaN
    }
    if (inMin == inMax) {
        return Double.NaN
    }
    return outMin + (outMax - outMin) * (x - inMin) / (inMax - inMin)
}
