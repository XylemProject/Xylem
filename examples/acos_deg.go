// xylem:job xylem:math.acos_deg
// xylem:function acos_deg_go

package examples

import "math"

func acos_deg_go(x float64) float64 {
	if (x < -1.0 || x > 1.0) { return math.NaN(); }
	return math.Acos(x) * (180.0 / math.Pi)
}
