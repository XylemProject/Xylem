// xylem:job xylem:math.wrap_degrees
// xylem:function wrap_degrees_go

package examples

import "math"

func wrap_degrees_go(d float64) float64 {
	var r float64 = math.Mod(d + 180.0, 360.0)
	if (r < 0.0) { r += 360.0; }
	return r - 180.0
}
