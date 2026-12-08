// xylem:job xylem:math.bounce
// xylem:function bounce_go

package examples

import "math"

func bounce_go(x float64) float64 {
	var r float64 = math.Mod(x, 2.0)
	if (r < 0.0) { r += 2.0; }
	return 1.0 - math.Abs(r - 1.0)
}
