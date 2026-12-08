// xylem:job xylem:math.deg_norm
// xylem:function deg_norm_go

package examples

import "math"

func deg_norm_go(d float64) float64 {
	var r float64 = math.Mod(d, 360.0)
	if (r < 0.0) { r += 360.0; }
	return r
}
