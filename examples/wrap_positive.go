// xylem:job xylem:math.wrap_positive
// xylem:function wrap_positive_go

package examples

import "math"

func wrap_positive_go(x float64, period float64) float64 {
	var r float64 = math.Mod(x, period)
	if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
		r += period
	}
	return r
}
