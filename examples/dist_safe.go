// xylem:job xylem:math.dist_safe
// xylem:function dist_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func dist_safe_go(x1 float64, y1 float64, x2 float64, y2 float64) float64 {
	if (!cIsFinite(x1) || !cIsFinite(y1) || !cIsFinite(x2) || !cIsFinite(y2)) {
		return math.NaN()
	}
	return math.Hypot(x2 - x1, y2 - y1)
}
