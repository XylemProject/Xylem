// xylem:job xylem:math.hypot_deg
// xylem:function hypot_deg_go

package examples

import "math"

func hypot_deg_go(a float64, b float64) float64 {
	const rad2deg = 180.0 / 3.14159265358979323846
	var h float64 = math.Hypot(a, b)
	if (h == 0.0) {
		return math.NaN()
	}
	return math.Asin(a / h) * rad2deg
}
