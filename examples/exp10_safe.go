// xylem:job xylem:math.exp10_safe
// xylem:function exp10_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func exp10_safe_go(x float64) float64 {
	if (!cIsFinite(x)) {
		return math.NaN()
	}
	var result float64 = math.Pow(10.0, x)
	if (!cIsFinite(result)) {
		return math.NaN()
	}
	return result
}
