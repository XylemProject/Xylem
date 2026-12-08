// xylem:job xylem:math.cbrt_safe
// xylem:function cbrt_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func cbrt_safe_go(x float64) float64 {
	if (!cIsFinite(x)) {
		return math.NaN()
	}
	return math.Copysign(math.Pow(math.Abs(x), 1.0 / 3.0), x)
}
