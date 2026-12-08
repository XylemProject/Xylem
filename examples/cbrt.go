// xylem:job xylem:math.cbrt
// xylem:function cbrt_go

package examples

import "math"

func cbrt_go(x float64) float64 {
	return math.Copysign(math.Pow(math.Abs(x), 1.0 / 3.0), x)
}
