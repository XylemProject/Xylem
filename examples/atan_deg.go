// xylem:job xylem:math.atan_deg
// xylem:function atan_deg_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func atan_deg_go(x float64) float64 {
	if (!cIsFinite(x)) { return math.NaN(); }
	return math.Atan(x) * (180.0 / math.Pi)
}
