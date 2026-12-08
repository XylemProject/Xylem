// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_go

package examples

import "math"

func angle_between_2d_go(x1, y1, x2, y2 float64) float64 {
	return math.Atan2(math.Abs(x1*y2-y1*x2), x1*x2+y1*y2)
}
