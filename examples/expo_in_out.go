// xylem:job xylem:math.expo_in_out
// xylem:function expo_in_out_go

package examples

import "math"

func expo_in_out_go(t float64) float64 {
	if (t == 0.0) {
		return 0.0
	}
	if (t == 1.0) {
		return 1.0
	}
	if (t < 0.5) {
		return 0.5 * math.Pow(2.0, 20.0 * t - 10.0)
	}
	return 1.0 - 0.5 * math.Pow(2.0, -20.0 * t + 10.0)
}
