// xylem:job xylem:math.bounce_in
// xylem:function bounce_in_go

package examples

func bounce_out_from_in(t float64) float64 {
	if (t < 1.0 / 2.75) {
		return 7.5625 * t * t
	}
	if (t < 2.0 / 2.75) {
		var u float64 = t - 1.5 / 2.75
		return 7.5625 * u * u + 0.75
	}
	if (t < 2.5 / 2.75) {
		var u float64 = t - 2.25 / 2.75
		return 7.5625 * u * u + 0.9375
	}
	{
		var u float64 = t - 2.625 / 2.75
		return 7.5625 * u * u + 0.984375
	}
}

func bounce_in_go(t float64) float64 {
	return 1.0 - bounce_out_from_in(1.0 - t)
}
