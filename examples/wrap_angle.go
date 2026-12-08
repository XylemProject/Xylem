// xylem:job xylem:math.wrap_angle
// xylem:function wrap_angle_go

package examples

import "math"

func wrap_angle_go(a float64) float64 {
	const pi = 3.14159265358979323846
	const tau = 2.0 * pi
	var r float64 = math.Mod(a + pi, tau)
	if (r < 0.0) { r += tau; }
	return r - pi
}
