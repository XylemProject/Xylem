// xylem:job xylem:math.angle_diff
// xylem:function angle_diff_go

package examples

import "math"

func angle_diff_go(a float64, b float64) float64 {
	const pi = 3.14159265358979323846
	const tau = 2.0 * pi
	var r float64 = math.Mod(b - a + pi, tau)
	if (r < 0.0) { r += tau; }
	return r - pi
}
