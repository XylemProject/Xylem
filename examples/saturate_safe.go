// xylem:job xylem:math.saturate_safe
// xylem:function saturate_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func saturate_safe_go(value float64) float64 {
	if (!cIsFinite(value)) {
		return math.NaN()
	}
	if (value < 0.0) { return 0.0; }
	if (value > 1.0) { return 1.0; }
	return value
}
