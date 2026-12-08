// xylem:job xylem:math.step
// xylem:function step_kt

fun step_kt(edge: Double, x: Double): Int {
    if (x < edge) {
        return 0
    }
    return 1
}
