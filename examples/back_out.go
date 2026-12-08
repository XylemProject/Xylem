// xylem:job xylem:math.back_out
// xylem:function back_out_go

package examples

func back_out_go(t float64) float64 {
	var u float64 = t - 1.0
	return 1.0 + u * u * (2.70158 * u + 1.70158)
}
