// xylem:job xylem:math.angle_lerp_deg
// xylem:function angle_lerp_deg_go

package examples

import "math"

func euclid_mod(x float64, period float64) float64 {
	var r float64 = math.Mod(x, period)
	if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
		r += period
	}
	return r
}

func angle_lerp_deg_go(a float64, b float64, t float64) float64 {
	const turn = 360.0
	const half = 180.0
	var diff float64 = euclid_mod(b - a + half, turn) - half
	return euclid_mod(a + diff * t, turn)
}
