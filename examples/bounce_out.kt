// xylem:job xylem:math.bounce_out
// xylem:function bounce_out_kt

fun bounce_out_kt(t: Double): Double = bounceOut(t)

private fun bounceOut(t: Double): Double =
    if (t < 1 / 2.75) {
        7.5625 * t * t
    } else if (t < 2 / 2.75) {
        7.5625 * Math.pow(t - 1.5 / 2.75, 2.0) + 0.75
    } else if (t < 2.5 / 2.75) {
        7.5625 * Math.pow(t - 2.25 / 2.75, 2.0) + 0.9375
    } else {
        7.5625 * Math.pow(t - 2.625 / 2.75, 2.0) + 0.984375
    }
