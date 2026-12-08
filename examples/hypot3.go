// xylem:job xylem:math.hypot3
// xylem:function hypot3_go

package examples

import "math"

func hypot3_go(a float64, b float64, c float64) float64 {
	return math.Sqrt(a * a + b * b + c * c)
}
