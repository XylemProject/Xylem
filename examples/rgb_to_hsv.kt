// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_kt

// Python float `a % b` (floor-mod: result takes the sign of b), not truncating rem.
private fun pyMod(a: Double, b: Double): Double {
    var r = a % b
    if (r != 0.0 && ((r < 0.0) != (b < 0.0))) {
        r += b
    }
    return r
}

fun rgb_to_hsv_kt(r: Double, g: Double, b: Double): Triple<Double, Double, Double> {
    // Python max(r, g, b) / min(r, g, b): first item, replaced only by a strictly larger / smaller one.
    var high = r
    if (g > high) {
        high = g
    }
    if (b > high) {
        high = b
    }
    var low = r
    if (g < low) {
        low = g
    }
    if (b < low) {
        low = b
    }
    if (high == low) {
        return Triple(0.0, 0.0, high)
    }
    val d = high - low
    val s = d / high
    val h: Double
    if (high == r) {
        h = pyMod((g - b) / d, 6.0)
    } else if (high == g) {
        h = (b - r) / d + 2.0
    } else {
        h = (r - g) / d + 4.0
    }
    return Triple(h / 6.0, s, high)
}
