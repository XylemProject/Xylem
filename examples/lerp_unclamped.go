// xylem:job xylem:math.lerp_unclamped
// xylem:function lerp_unclamped_go

package examples

func lerp_unclamped_go(a float64, b float64, t float64) float64 {
	return a + (b - a) * t
}
