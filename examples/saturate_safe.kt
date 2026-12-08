// xylem:job xylem:math.saturate_safe
// xylem:function saturate_safe_kt

fun saturate_safe_kt(value: Double): Double {
    if (!value.isFinite()) {
        return Double.NaN
    }
    if (value < 0.0) {
        return 0.0
    }
    if (value > 1.0) {
        return 1.0
    }
    return value
}
