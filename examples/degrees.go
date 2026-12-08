// xylem:job xylem:math.degrees
// xylem:function degrees_go

package examples

import "math"

func degrees_go(r float64) float64 {
	return r * (180.0 / math.Pi)
}
