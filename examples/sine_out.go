// xylem:job xylem:math.sine_out
// xylem:function sine_out_go

package examples

import "math"

func sine_out_go(t float64) float64 {
	return math.Sin(t * math.Pi / 2.0)
}
