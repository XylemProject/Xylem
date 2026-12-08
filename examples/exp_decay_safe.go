// xylem:job xylem:math.exp_decay_safe
// xylem:function exp_decay_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func exp_decay_safe_go(value float64, rate float64, t float64) float64 {
	if (!cIsFinite(value) || !cIsFinite(rate) || !cIsFinite(t)) {
		return math.NaN()
	}
	if (t < 0.0) {
		return math.NaN()
	}
	return value * math.Exp(-rate * t)
}
