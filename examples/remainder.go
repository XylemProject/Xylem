// xylem:job xylem:math.remainder
// xylem:function remainder_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func remainder_go(x float64, y float64) float64 {
	if (!cIsFinite(x) || !cIsFinite(y) || y == 0.0) { return math.NaN(); }
	return math.Remainder(x, y)
}
