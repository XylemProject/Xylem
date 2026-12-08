// xylem:job xylem:math.exp2_safe
// xylem:function exp2_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func exp2_safe_go(x float64) float64 {
	if (!cIsFinite(x)) {
		return math.NaN()
	}
	var result float64 = math.Exp2(x)
	if (!cIsFinite(result)) {
		return math.NaN()
	}
	return result
}
