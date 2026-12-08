// xylem:job xylem:math.copysign
// xylem:function copysign_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func copysign_go(x float64, y float64) float64 {
	if (!cIsFinite(x) || !cIsFinite(y)) { return math.NaN(); }
	if (y < 0.0) { return -math.Abs(x); }
	return math.Abs(x)
}
