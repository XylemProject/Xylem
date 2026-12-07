// xylem:job xylem:util.clamp
// xylem:function clamp_kt

fun clamp_kt(value: Int, minimum: Int, maximum: Int): Int {
    if (value < minimum) {
        return minimum
    }
    if (value > maximum) {
        return maximum
    }
    return value
}
