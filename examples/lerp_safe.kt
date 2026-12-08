// xylem:job xylem:math.lerp_safe
// xylem:function lerp_safe_kt

fun lerp_safe_kt(start: Double, end: Double, t: Double): Double {
    if (!(start.isFinite() && end.isFinite() && t.isFinite())) {
        return Double.NaN
    }
    return start + (end - start) * t
}
