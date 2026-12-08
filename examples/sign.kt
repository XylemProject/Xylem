// xylem:job xylem:math.sign
// xylem:function sign_kt

fun sign_kt(value: Double): Int {
    if (value < 0.0) {
        return -1
    }
    if (value > 0.0) {
        return 1
    }
    return 0
}
