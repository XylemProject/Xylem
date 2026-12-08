// xylem:job xylem:math.mix
// xylem:function mix_go

package examples

func mix_go(a float64, b float64, t float64) float64 {
	return a + (b - a) * t
}
