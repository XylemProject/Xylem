// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_go

package examples

import "math"

func atan2_deg_go(y float64, x float64) float64 {
	var r float64 = math.Atan2(y, x) * (180.0 / math.Pi)
	if (r <= -180.0) { r += 360.0; }
	return r
}
