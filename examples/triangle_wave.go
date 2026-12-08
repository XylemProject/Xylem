// xylem:job xylem:math.triangle_wave
// xylem:function triangle_wave_go

package examples

import "math"

func triangle_wave_go(x float64) float64 {
	var r float64 = math.Mod(x, 1.0)
	if (r < 0.0) { r += 1.0; }
	return 1.0 - math.Abs(2.0 * r - 1.0)
}
