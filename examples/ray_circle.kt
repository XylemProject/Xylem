// xylem:job xylem:physics.ray_circle
// xylem:function ray_circle_kt

fun ray_circle_kt(rx: Double, ry: Double, rdx: Double, rdy: Double, cx: Double, cy: Double, cr: Double): Double {
    val fx = rx - cx
    val fy = ry - cy
    val c = fx * fx + fy * fy - cr * cr
    if (c <= 0.0) {
        return 0.0
    }
    val a = rdx * rdx + rdy * rdy
    if (a == 0.0) {
        return -1.0
    }
    val b = fx * rdx + fy * rdy
    val disc = b * b - a * c
    if (disc < 0.0) {
        return -1.0
    }
    val t = (-b - kotlin.math.sqrt(disc)) / a
    if (t < 0.0) {
        return -1.0
    }
    return t
}
