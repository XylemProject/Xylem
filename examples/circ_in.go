// xylem:job xylem:math.circ_in
// xylem:function circ_in_go

package examples

import "math"

func circ_in_go(t float64) float64 {
	return 1.0 - math.Sqrt(1.0 - t)
}
