// xylem:job xylem:math.hypot_safe
// xylem:function hypot_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func hypot_safe_go(a float64, b float64) float64 {
	if (!cIsFinite(a) || !cIsFinite(b)) { return math.NaN(); }
	return math.Hypot(a, b)
}
