// xylem:job xylem:math.wrap_pi
// xylem:function wrap_pi_go

package examples

import "math"

func wrap_pi_go(a float64) float64 {
	const pi = 3.14159265358979323846
	const tau = 2.0 * pi
	var r float64 = math.Mod(a, tau)
	if (r < 0.0) { r += tau; }
	if (r > pi) { r -= tau; }
	return r
}
