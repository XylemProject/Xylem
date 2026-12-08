// xylem:job xylem:math.remap_safe
// xylem:function remap_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func remap_safe_go(x float64, in_min float64, in_max float64, out_min float64, out_max float64) float64 {
	if (!cIsFinite(x) || !cIsFinite(in_min) || !cIsFinite(in_max) || !cIsFinite(out_min) || !cIsFinite(out_max)) {
		return math.NaN()
	}
	if (in_min == in_max) { return math.NaN(); }
	return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min)
}
