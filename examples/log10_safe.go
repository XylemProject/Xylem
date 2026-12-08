// xylem:job xylem:math.log10_safe
// xylem:function log10_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func log10_safe_go(x float64) float64 {
	if (!cIsFinite(x) || x <= 0.0) { return math.NaN(); }
	return math.Log10(x)
}
