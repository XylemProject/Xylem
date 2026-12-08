// xylem:job xylem:math.saw
// xylem:function saw_go

package examples

import "math"

func saw_go(x float64) float64 {
	var r float64 = math.Mod(x, 1.0)
	if (r < 0.0) { r += 1.0; }
	return r
}
