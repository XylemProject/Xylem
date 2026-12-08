// xylem:job xylem:math.expm1
// xylem:function expm1_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func expm1_go(x float64) float64 {
	if (!cIsFinite(x)) { return math.NaN(); }
	return math.Expm1(x)
}
