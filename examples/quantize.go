// xylem:job xylem:math.quantize
// xylem:function quantize_go

package examples

import "math"

func quantize_go(x float64, step float64) float64 {
	return math.Floor(x / step) * step
}
