// xylem:job xylem:math.triangle
// xylem:function triangle_go

package examples

import "math"

func triangle_go(x float64) float64 {
	var r float64 = math.Mod(x, 2.0)
	if (r < 0.0) { r += 2.0; }
	return math.Abs(r - 1.0)
}
