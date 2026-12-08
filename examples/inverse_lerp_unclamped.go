// xylem:job xylem:math.inverse_lerp_unclamped
// xylem:function inverse_lerp_unclamped_go

package examples

import "math"

func inverse_lerp_unclamped_go(a float64, b float64, x float64) float64 {
	if (a == b) {
		return math.NaN()
	}
	return (x - a) / (b - a)
}
