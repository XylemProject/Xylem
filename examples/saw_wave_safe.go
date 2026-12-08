// xylem:job xylem:math.saw_wave_safe
// xylem:function saw_wave_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func saw_wave_safe_go(x float64) float64 {
	if (!cIsFinite(x)) {
		return math.NaN()
	}
	return x - math.Floor(x)
}
