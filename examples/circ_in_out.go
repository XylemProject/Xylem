// xylem:job xylem:math.circ_in_out
// xylem:function circ_in_out_go

package examples

import "math"

func circ_in_out_go(t float64) float64 {
	if (t < 0.5) {
		return 0.5 * (1.0 - math.Sqrt(1.0 - 2.0 * t))
	}
	return 0.5 * (math.Sqrt(2.0 * t - 1.0) + 1.0)
}
