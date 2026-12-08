// xylem:job xylem:math.pulse_safe
// xylem:function pulse_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func pulse_safe_go(x float64, duty float64) float64 {
	if (!cIsFinite(x) || !cIsFinite(duty)) {
		return math.NaN()
	}
	if (duty <= 0.0 || duty >= 1.0) {
		return math.NaN()
	}
	var r float64 = math.Mod(x, 1.0)
	if (r < 0.0) { r += 1.0; }
	if r < duty {
		return 1.0
	}
	return 0.0
}
