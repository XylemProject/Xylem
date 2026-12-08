// xylem:job xylem:math.wrap_180
// xylem:function wrap_180_go

package examples

import "math"

func wrap_180_go(d float64) float64 {
	var r float64 = math.Mod(d, 360.0)
	if (r < 0.0) { r += 360.0; }
	if (r > 180.0) { r -= 360.0; }
	return r
}
