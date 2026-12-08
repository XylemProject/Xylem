// xylem:job xylem:math.manhattan
// xylem:function manhattan_go

package examples

import "math"

func manhattan_go(x1 float64, y1 float64, x2 float64, y2 float64) float64 {
	return math.Abs(x2 - x1) + math.Abs(y2 - y1)
}
