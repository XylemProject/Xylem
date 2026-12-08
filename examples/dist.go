// xylem:job xylem:math.dist
// xylem:function dist_go

package examples

import "math"

func dist_go(x1 float64, y1 float64, x2 float64, y2 float64) float64 {
	return math.Hypot(x2 - x1, y2 - y1)
}
