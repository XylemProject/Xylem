// xylem:job xylem:math.wrap_degrees_safe
// xylem:function wrap_degrees_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func wrap_degrees_safe_go(d float64) float64 {
	var r float64
	if (!cIsFinite(d)) { return math.NaN(); }
	r = math.Mod(d + 180.0, 360.0)
	if (r < 0.0) { r += 360.0; }
	return r - 180.0
}
