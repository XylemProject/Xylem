// xylem:job xylem:math.gain
// xylem:function gain_go

package examples

import "math"

func gain_go(x float64) float64 {
	if (x < 0.5) {
		return 0.5 * math.Sqrt(2.0 * x)
	}
	return 1.0 - 0.5 * math.Sqrt(2.0 * (1.0 - x))
}
