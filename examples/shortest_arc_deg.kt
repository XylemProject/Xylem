// xylem:job xylem:math.shortest_arc_deg
// xylem:function shortest_arc_deg_kt

fun shortest_arc_deg_kt(a: Double, b: Double): Double {
    var d = pyMod(b - a, 360.0)
    if (d > 180.0) {
        d -= 360.0
    }
    return d
}

private fun pyMod(a: Double, b: Double): Double {
    // Python float %: fmod, then shift into the divisor's sign (CPython float_rem).
    var mod = a % b
    if (mod != 0.0) {
        if ((b < 0.0) != (mod < 0.0)) {
            mod += b
        }
    } else {
        mod = Math.copySign(0.0, b)
    }
    return mod
}
