// xylem:job xylem:math.wrap_angle_safe
// xylem:function wrap_angle_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func wrap_angle_safe_go(a float64) float64 {
	if (!cIsFinite(a)) {
		return math.NaN()
	}
	const pi = 3.14159265358979323846
	const tau = 2.0 * pi
	var r float64 = math.Mod(a + pi, tau)
	if (r < 0.0) { r += tau; }
	return r - pi
}
