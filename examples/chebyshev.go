// xylem:job xylem:math.chebyshev
// xylem:function chebyshev_go

package examples

import "math"

func chebyshev_go(x1 float64, y1 float64, x2 float64, y2 float64) float64 {
	var dx float64 = math.Abs(x2 - x1)
	var dy float64 = math.Abs(y2 - y1)
	if dx > dy {
		return dx
	}
	return dy
}
