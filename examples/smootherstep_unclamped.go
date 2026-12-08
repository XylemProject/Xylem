// xylem:job xylem:math.smootherstep_unclamped
// xylem:function smootherstep_unclamped_go

package examples

import "math"

func smootherstep_unclamped_go(edge0 float64, edge1 float64, x float64) float64 {
	if (edge0 == edge1) {
		return math.NaN()
	}
	var t float64 = (x - edge0) / (edge1 - edge0)
	return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)
}
