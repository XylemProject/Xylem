// xylem:job xylem:math.sinc
// xylem:function sinc_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func sinc_go(x float64) float64 {
	if (!cIsFinite(x)) { return math.NaN(); }
	if (x == 0.0) { return 1.0; }
	return math.Sin(x) / x
}
