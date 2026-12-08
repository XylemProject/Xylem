// xylem:job xylem:math.floor_to
// xylem:function floor_to_go

package examples

import "math"

func floor_to_go(x float64, step float64) float64 {
	return math.Floor(x / step) * step
}
