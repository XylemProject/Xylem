// xylem:job xylem:math.shortest_arc_deg
// xylem:function shortest_arc_deg_go

package examples

import "math"

func euclid_mod(x float64, period float64) float64 {
	var r float64 = math.Mod(x, period)
	if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
		r += period
	}
	return r
}

func shortest_arc_deg_go(a float64, b float64) float64 {
	const turn = 360.0
	var d float64 = euclid_mod(b - a, turn)
	if (d > 180.0) {
		d -= turn
	}
	return d
}
