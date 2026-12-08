// xylem:job xylem:math.saw_wave
// xylem:function saw_wave_go

package examples

import "math"

func saw_wave_go(x float64) float64 {
	return x - math.Floor(x)
}
