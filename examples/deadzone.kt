// xylem:job xylem:math.deadzone
// xylem:function deadzone_kt

fun deadzone_kt(value: Double, threshold: Double): Double {
    var th = threshold
    if (th < 0.0) {
        th = -th
    }
    if (value < 0.0) {
        if (-value <= th) {
            return 0.0
        }
        return value
    }
    if (value <= th) {
        return 0.0
    }
    return value
}
