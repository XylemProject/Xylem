// xylem:job xylem:math.bias_safe
// xylem:function bias_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func bias_safe_go(x float64, bias float64) float64 {
	if (!cIsFinite(x) || !cIsFinite(bias)) {
		return math.NaN()
	}
	return math.Pow(x, math.Log(bias) / math.Log(0.5))
}
