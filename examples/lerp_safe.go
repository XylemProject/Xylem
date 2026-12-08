// xylem:job xylem:math.lerp_safe
// xylem:function lerp_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func lerp_safe_go(start float64, end float64, t float64) float64 {
	if (!cIsFinite(start) || !cIsFinite(end) || !cIsFinite(t)) { return math.NaN(); }
	return start + (end - start) * t
}
