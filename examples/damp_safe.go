// xylem:job xylem:math.damp_safe
// xylem:function damp_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func damp_safe_go(current float64, target float64, rate float64, dt float64) float64 {
	if (!cIsFinite(current) || !cIsFinite(target) || !cIsFinite(rate) || !cIsFinite(dt)) {
		return math.NaN()
	}
	if (dt <= 0.0) {
		return math.NaN()
	}
	return current + (target - current) * (1.0 - math.Exp(-rate * dt))
}
