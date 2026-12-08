// xylem:job xylem:math.tan_deg
// xylem:function tan_deg_go

package examples

import "math"

func tan_deg_go(d float64) float64 {
	var r float64 = math.Mod(d, 180.0)
	if (r < 0.0) { r += 180.0; }
	if (r == 90.0) { return math.NaN(); }
	return math.Tan(d * (math.Pi / 180.0))
}
