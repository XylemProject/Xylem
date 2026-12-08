// xylem:job xylem:math.median3
// xylem:function median3_kt

fun median3_kt(x: Double, y: Double, z: Double): Double {
    var a = x
    var b = y
    var c = z
    if (a > b) {
        val tmp = a
        a = b
        b = tmp
    }
    if (b > c) {
        val tmp = b
        b = c
        c = tmp
    }
    if (a > b) {
        val tmp = a
        a = b
        b = tmp
    }
    return b
}
