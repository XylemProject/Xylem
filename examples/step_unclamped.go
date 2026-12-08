// xylem:job xylem:math.step_unclamped
// xylem:function step_unclamped_go

package examples

import "math"

func step_unclamped_go(edge float64, x float64, width float64) float64 {
	if (width <= 0.0) {
		return math.NaN()
	}
	return (x - edge) / width + 0.5
}
