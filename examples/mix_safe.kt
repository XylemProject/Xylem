// xylem:job xylem:math.mix_safe
// xylem:function mix_safe_kt

fun mix_safe_kt(a: Double, b: Double, t: Double): Double {
    if (!(a.isFinite() && b.isFinite() && t.isFinite())) {
        return Double.NaN
    }
    return a + (b - a) * t
}
