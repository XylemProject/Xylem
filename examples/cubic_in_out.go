// xylem:job xylem:math.cubic_in_out
// xylem:function cubic_in_out_go

package examples

func cubic_in_out_go(t float64) float64 {
	if (t < 0.5) {
		return 4.0 * t * t * t
	}
	{
		var u float64 = 1.0 - t
		return 1.0 - 4.0 * u * u * u
	}
}
