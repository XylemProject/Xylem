// xylem:job xylem:math.approach
// xylem:function approach_kt

fun approach_kt(current: Double, target: Double, step: Double): Double {
    var s = step
    if (s < 0.0) {
        s = -s
    }
    if (current < target) {
        val nextValue = current + s
        if (nextValue > target) {
            return target
        }
        return nextValue
    }
    val nextValue = current - s
    if (nextValue < target) {
        return target
    }
    return nextValue
}
