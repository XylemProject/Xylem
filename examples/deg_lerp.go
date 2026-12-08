// xylem:job xylem:math.deg_lerp
// xylem:function deg_lerp_go

package examples

import "math"

func euclid_mod(x float64, period float64) float64 {
	var r float64 = math.Mod(x, period)
	if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
		r += period
	}
	return r
}

func deg_lerp_go(a float64, b float64, t float64) float64 {
	const turn = 360.0
	const half = 180.0
	var d float64 = euclid_mod(b - a + half, turn) - half
	return a + d * t
}
