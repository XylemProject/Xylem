// xylem:job xylem:math.hypot4
// xylem:function hypot4_go

package examples

import "math"

func hypot4_go(a float64, b float64, c float64, d float64) float64 {
	return math.Sqrt(a * a + b * b + c * c + d * d)
}
