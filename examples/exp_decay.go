// xylem:job xylem:math.exp_decay
// xylem:function exp_decay_go

package examples

import "math"

func exp_decay_go(value float64, rate float64, t float64) float64 {
	return value * math.Exp(-rate * t)
}
