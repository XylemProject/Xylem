// xylem:job xylem:math.exp2_safe
// xylem:function exp2_safe_kt

fun exp2_safe_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    val r = Math.pow(2.0, x)
    if (r.isInfinite()) {
        // Python's math.pow raises OverflowError here; the job maps it to None.
        return Double.NaN
    }
    return r
}
