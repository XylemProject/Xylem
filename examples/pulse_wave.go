// xylem:job xylem:math.pulse_wave
// xylem:function pulse_wave_go

package examples

import "math"

func pulse_wave_go(x float64, duty float64) float64 {
	if (duty <= 0.0 || duty >= 1.0) {
		return math.NaN()
	}
	var r float64 = math.Mod(x, 1.0)
	if (r < 0.0) { r += 1.0; }
	if r < duty {
		return 1.0
	}
	return 0.0
}
