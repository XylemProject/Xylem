// xylem:job xylem:math.smoothstep_unclamped
// xylem:function smoothstep_unclamped_go

package examples

import "math"

func smoothstep_unclamped_go(edge0 float64, edge1 float64, x float64) float64 {
	if (edge0 == edge1) {
		return math.NaN()
	}
	var t float64 = (x - edge0) / (edge1 - edge0)
	return t * t * (3.0 - 2.0 * t)
}
