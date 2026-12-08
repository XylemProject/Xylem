// xylem:job xylem:math.smootherstep
// xylem:function smootherstep_go

package examples

func smootherstep_go(edge0 float64, edge1 float64, x float64) float64 {
	var t float64 = (x - edge0) / (edge1 - edge0)
	if (t < 0.0) {
		return 0.0
	}
	if (t > 1.0) {
		return 1.0
	}
	return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)
}
