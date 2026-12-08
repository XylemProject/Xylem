// xylem:job xylem:math.expo_in
// xylem:function expo_in_go

package examples

import "math"

func expo_in_go(t float64) float64 {
	if (t == 0.0) {
		return 0.0
	}
	return math.Pow(2.0, 10.0 * (t - 1.0))
}
