// xylem:job xylem:math.inverse_lerp_safe
// xylem:function inverse_lerp_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func inverse_lerp_safe_go(a float64, b float64, x float64) float64 {
	if (!cIsFinite(a) || !cIsFinite(b) || !cIsFinite(x) || a == b) {
		return math.NaN()
	}
	return (x - a) / (b - a)
}
