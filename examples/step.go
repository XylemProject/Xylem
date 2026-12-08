// xylem:job xylem:math.step
// xylem:function step_go

package examples

func step_go(edge float64, x float64) float64 {
	if (x < edge) {
		return 0.0
	}
	return 1.0
}
