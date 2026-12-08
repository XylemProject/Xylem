// xylem:job xylem:render.lerp_color_rgb
// xylem:function lerp_color_rgb_kt

fun lerp_color_rgb_kt(r1: Double, g1: Double, b1: Double, r2: Double, g2: Double, b2: Double, t: Double): Triple<Double, Double, Double> =
    Triple(r1 + (r2 - r1) * t, g1 + (g2 - g1) * t, b1 + (b2 - b1) * t)
