// xylem:job xylem:math.mix_safe
// xylem:function mix_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func mix_safe_go(a float64, b float64, t float64) float64 {
	if (!cIsFinite(a) || !cIsFinite(b) || !cIsFinite(t)) {
		return math.NaN()
	}
	return a + (b - a) * t
}
