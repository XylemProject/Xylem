// xylem:job xylem:math.lerp_angle
// xylem:function lerp_angle_go

package examples

import "math"

func euclid_mod(x float64, period float64) float64 {
	var r float64 = math.Mod(x, period)
	if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
		r += period
	}
	return r
}

func lerp_angle_go(a float64, b float64, t float64) float64 {
	const pi = 3.14159265358979323846
	const tau = 2.0 * pi
	var d float64 = euclid_mod(b - a + pi, tau) - pi
	return a + d * t
}
