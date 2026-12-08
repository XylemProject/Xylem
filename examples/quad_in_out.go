// xylem:job xylem:math.quad_in_out
// xylem:function quad_in_out_go

package examples

func quad_in_out_go(t float64) float64 {
	if (t < 0.5) {
		return 2.0 * t * t
	}
	return -1.0 + (4.0 - 2.0 * t) * t
}
