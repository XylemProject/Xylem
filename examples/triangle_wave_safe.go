// xylem:job xylem:math.triangle_wave_safe
// xylem:function triangle_wave_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func triangle_wave_safe_go(x float64) float64 {
	var r float64
	if (!cIsFinite(x)) { return math.NaN(); }
	r = math.Mod(x, 1.0)
	if (r < 0.0) { r += 1.0; }
	return 1.0 - math.Abs(2.0 * r - 1.0)
}
