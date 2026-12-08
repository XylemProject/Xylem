// xylem:job xylem:math.square_wave
// xylem:function square_wave_go

package examples

import "math"

func square_wave_go(x float64) float64 {
	var r float64 = math.Mod(x, 2.0)
	if (r < 0.0) { r += 2.0; }
	if r < 1.0 {
		return 1.0
	}
	return 0.0
}
