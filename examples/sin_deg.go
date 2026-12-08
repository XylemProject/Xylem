// xylem:job xylem:math.sin_deg
// xylem:function sin_deg_go

package examples

import "math"

func sin_deg_go(d float64) float64 {
	return math.Sin(d * (math.Pi / 180.0))
}
