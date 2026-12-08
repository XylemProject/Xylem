// xylem:job xylem:math.round_to
// xylem:function round_to_go

package examples

import "math"

func round_to_go(x float64, step float64) float64 {
	return math.Floor((x + step / 2.0) / step) * step
}
