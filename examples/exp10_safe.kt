// xylem:job xylem:math.exp10_safe
// xylem:function exp10_safe_kt

fun exp10_safe_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    val r = Math.pow(10.0, x)
    if (r.isInfinite()) {
        // Python's math.pow raises OverflowError here; the job maps it to None.
        return Double.NaN
    }
    return r
}
