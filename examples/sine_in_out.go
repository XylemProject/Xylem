// xylem:job xylem:math.sine_in_out
// xylem:function sine_in_out_go

package examples

import "math"

func sine_in_out_go(t float64) float64 {
	return 0.5 * (1.0 - math.Cos(math.Pi * t))
}
