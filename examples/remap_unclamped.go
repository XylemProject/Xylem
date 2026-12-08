// xylem:job xylem:math.remap_unclamped
// xylem:function remap_unclamped_go

package examples

import "math"

func remap_unclamped_go(x float64, in_min float64, in_max float64, out_min float64, out_max float64) float64 {
	if (in_min == in_max) {
		return math.NaN()
	}
	return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min)
}
