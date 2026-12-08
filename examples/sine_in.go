// xylem:job xylem:math.sine_in
// xylem:function sine_in_go

package examples

import "math"

func sine_in_go(t float64) float64 {
	return 1.0 - math.Cos(t * math.Pi / 2.0)
}
