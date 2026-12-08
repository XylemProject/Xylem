// xylem:job xylem:math.approx_equal
// xylem:function approx_equal_go
// xylem:returns optional_bool

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func approx_equal_go(x float64, y float64, eps float64) int {
	if (!cIsFinite(x) || !cIsFinite(y) || !cIsFinite(eps) || eps < 0.0) {
		return -1
	}
	if (math.Abs(x - y) <= eps) { return 1; }
	return 0
}
