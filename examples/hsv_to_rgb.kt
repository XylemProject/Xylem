// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_kt

// Python float `a % b` (floor-mod: result takes the sign of b), not truncating rem.
private fun pyMod(a: Double, b: Double): Double {
    var r = a % b
    if (r != 0.0 && ((r < 0.0) != (b < 0.0))) {
        r += b
    }
    return r
}

fun hsv_to_rgb_kt(h: Double, s: Double, v: Double): Triple<Double, Double, Double> {
    if (s == 0.0) {
        return Triple(v, v, v)
    }
    val hh = pyMod(h, 1.0) * 6.0
    val i = kotlin.math.floor(hh)
    val f = hh - i
    val p = v * (1.0 - s)
    val q = v * (1.0 - s * f)
    val t = v * (1.0 - s * (1.0 - f))
    if (i == 0.0) {
        return Triple(v, t, p)
    }
    if (i == 1.0) {
        return Triple(q, v, p)
    }
    if (i == 2.0) {
        return Triple(p, v, t)
    }
    if (i == 3.0) {
        return Triple(p, q, v)
    }
    if (i == 4.0) {
        return Triple(t, p, v)
    }
    return Triple(v, p, q)
}
