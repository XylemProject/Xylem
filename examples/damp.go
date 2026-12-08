// xylem:job xylem:math.damp
// xylem:function damp_go

package examples

import "math"

func damp_go(current float64, target float64, rate float64, dt float64) float64 {
	return current + (target - current) * (1.0 - math.Exp(-rate * dt))
}
