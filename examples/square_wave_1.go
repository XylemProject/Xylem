// xylem:job xylem:math.square_wave_1
// xylem:function square_wave_1_go

package examples

import "math"

func square_wave_1_go(x float64) float64 {
	var r float64 = math.Mod(x, 1.0)
	if (r < 0.0) { r += 1.0; }
	if r < 0.5 {
		return 1.0
	}
	return 0.0
}
