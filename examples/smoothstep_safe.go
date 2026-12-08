// xylem:job xylem:math.smoothstep_safe
// xylem:function smoothstep_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func smoothstep_safe_go(edge0 float64, edge1 float64, x float64) float64 {
	if (!cIsFinite(edge0) || !cIsFinite(edge1) || !cIsFinite(x)) {
		return math.NaN()
	}
	if (edge0 == edge1) {
		return math.NaN()
	}
	var t float64 = (x - edge0) / (edge1 - edge0)
	if (t < 0.0) { t = 0.0; }
	if (t > 1.0) { t = 1.0; }
	return t * t * (3.0 - 2.0 * t)
}
