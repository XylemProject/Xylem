// xylem:job xylem:math.gain_safe
// xylem:function gain_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func gain_safe_go(x float64) float64 {
	if (!cIsFinite(x)) {
		return math.NaN()
	}
	if (x < 0.5) {
		return 0.5 * math.Sqrt(2.0 * x)
	}
	return 1.0 - 0.5 * math.Sqrt(2.0 * (1.0 - x))
}
