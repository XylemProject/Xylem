// xylem:job xylem:math.clamp01
// xylem:function clamp01_go

package examples

func clamp01_go(x float64) float64 {
	if (x < 0.0) { return 0.0; }
	if (x > 1.0) { return 1.0; }
	return x
}
