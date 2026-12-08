// xylem:job xylem:math.rad_norm
// xylem:function rad_norm_go

package examples

import "math"

func rad_norm_go(r float64) float64 {
	const tau = 6.28318530717958647692
	var v float64 = math.Mod(r, tau)
	if (v < 0.0) { v += tau; }
	return v
}
