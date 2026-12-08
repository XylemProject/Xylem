// xylem:job xylem:math.pulse
// xylem:function pulse_go

package examples

func pulse_go(x float64, low float64, high float64) float64 {
	if (low <= x && x <= high) {
		return 1.0
	}
	return 0.0
}
