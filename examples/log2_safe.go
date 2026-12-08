// xylem:job xylem:math.log2_safe
// xylem:function log2_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func log2_safe_go(x float64) float64 {
	if (!cIsFinite(x) || x <= 0.0) { return math.NaN(); }
	return math.Log2(x)
}
