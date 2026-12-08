// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_kt

// Python's max(a, b) / min(a, b): keep a unless b is strictly greater / smaller.
private fun pyMax(a: Double, b: Double): Double = if (b > a) b else a

private fun pyMin(a: Double, b: Double): Double = if (b < a) b else a

fun ray_aabb_kt(rx: Double, ry: Double, rdx: Double, rdy: Double, ax: Double, ay: Double, aw: Double, ah: Double): Double {
    var tMin = 0.0
    var tMax = Double.POSITIVE_INFINITY
    if (rdx == 0.0) {
        if (rx < ax || rx > ax + aw) {
            return -1.0
        }
    } else {
        var t1 = (ax - rx) / rdx
        var t2 = (ax + aw - rx) / rdx
        if (t1 > t2) {
            val tmp = t1
            t1 = t2
            t2 = tmp
        }
        tMin = pyMax(tMin, t1)
        tMax = pyMin(tMax, t2)
        if (tMin > tMax) {
            return -1.0
        }
    }
    if (rdy == 0.0) {
        if (ry < ay || ry > ay + ah) {
            return -1.0
        }
    } else {
        var t1 = (ay - ry) / rdy
        var t2 = (ay + ah - ry) / rdy
        if (t1 > t2) {
            val tmp = t1
            t1 = t2
            t2 = tmp
        }
        tMin = pyMax(tMin, t1)
        tMax = pyMin(tMax, t2)
        if (tMin > tMax) {
            return -1.0
        }
    }
    return tMin
}
