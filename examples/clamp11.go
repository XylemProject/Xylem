// xylem:job xylem:math.clamp11
// xylem:function clamp11_go

package examples

func clamp11_go(x float64) float64 {
	if (x < -1.0) { return -1.0; }
	if (x > 1.0) { return 1.0; }
	return x
}
