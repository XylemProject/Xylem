// xylem:job xylem:math.deadzone
// xylem:function deadzone_go

package examples

func deadzone_go(value float64, threshold float64) float64 {
	if (threshold < 0.0) {
		threshold = -threshold
	}
	if (value < 0.0) {
		if (-value <= threshold) {
			return 0.0
		}
		return value
	}
	if (value <= threshold) {
		return 0.0
	}
	return value
}
