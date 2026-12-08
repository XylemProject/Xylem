// xylem:job xylem:math.cos_deg
// xylem:function cos_deg_go

package examples

import "math"

func cos_deg_go(d float64) float64 {
	return math.Cos(d * (math.Pi / 180.0))
}
