// xylem:job xylem:math.hypot3_safe
// xylem:function hypot3_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func hypot3_safe_go(a float64, b float64, c float64) float64 {
	if (!cIsFinite(a) || !cIsFinite(b) || !cIsFinite(c)) {
		return math.NaN()
	}
	return math.Sqrt(a * a + b * b + c * c)
}
