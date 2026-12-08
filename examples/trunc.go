// xylem:job xylem:math.trunc
// xylem:function trunc_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func trunc_go(x float64) float64 {
	if (!cIsFinite(x)) { return math.NaN(); }
	return math.Trunc(x)
}
