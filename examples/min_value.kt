// xylem:job xylem:math.min_value
// xylem:function min_value_kt

fun min_value_kt(left: Double, right: Double): Double {
    if (left < right) {
        return left
    }
    return right
}
