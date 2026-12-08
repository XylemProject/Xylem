// xylem:job xylem:math.round
// xylem:function round_go

package examples

import "math"

func round_go(x float64) float64 {
	return math.Floor(x + 0.5)
}
