// xylem:job xylem:math.expo_out
// xylem:function expo_out_go

package examples

import "math"

func expo_out_go(t float64) float64 {
	if (t == 1.0) {
		return 1.0
	}
	return 1.0 - math.Pow(2.0, -10.0 * t)
}
