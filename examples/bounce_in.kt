// xylem:job xylem:math.bounce_in
// xylem:function bounce_in_kt

fun bounce_in_kt(t: Double): Double = 1 - bounceOut(1 - t)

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
