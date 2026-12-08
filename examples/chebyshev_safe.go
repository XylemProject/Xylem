// xylem:job xylem:math.chebyshev_safe
// xylem:function chebyshev_safe_go

package examples

import "math"

func cFmax(a, b float64) float64 {
	if math.IsNaN(a) {
		return b
	}
	if math.IsNaN(b) {
		return a
	}
	if a > b {
		return a
	}
	return b
}

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func chebyshev_safe_go(x1 float64, y1 float64, x2 float64, y2 float64) float64 {
	if (!cIsFinite(x1) || !cIsFinite(y1) || !cIsFinite(x2) || !cIsFinite(y2)) {
		return math.NaN()
	}
	return cFmax(math.Abs(x2 - x1), math.Abs(y2 - y1))
}
