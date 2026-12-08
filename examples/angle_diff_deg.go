// xylem:job xylem:math.angle_diff_deg
// xylem:function angle_diff_deg_go

package examples

import "math"

func angle_diff_deg_go(a float64, b float64) float64 {
	const turn = 360.0
	const half = 180.0
	var r float64 = math.Mod(b - a + half, turn)
	if (r < 0.0) { r += turn; }
	var d float64 = r - half
	if (d == -180.0) {
		d = 180.0
	}
	return d
}
