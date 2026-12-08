// xylem:job xylem:math.fract
// xylem:function fract_go

package examples

import "math"

func fract_go(x float64) float64 {
	return x - math.Floor(x)
}
