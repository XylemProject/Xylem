// xylem:job xylem:math.ceil_to
// xylem:function ceil_to_go

package examples

import "math"

func ceil_to_go(x float64, step float64) float64 {
	return math.Floor((x + step - 1.0) / step) * step
}
