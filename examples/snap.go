// xylem:job xylem:math.snap
// xylem:function snap_go

package examples

import "math"

func snap_go(x float64, step float64) float64 {
	return math.Floor((x + step / 2.0) / step) * step
}
