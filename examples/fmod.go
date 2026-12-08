// xylem:job xylem:math.fmod
// xylem:function fmod_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func fmod_go(x float64, y float64) float64 {
	if (!cIsFinite(x) || !cIsFinite(y) || y == 0.0) { return math.NaN(); }
	return math.Mod(x, y)
}
