// xylem:job xylem:math.log1p
// xylem:function log1p_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func log1p_go(x float64) float64 {
	if (!cIsFinite(x) || x <= -1.0) { return math.NaN(); }
	return math.Log1p(x)
}
