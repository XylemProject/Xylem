// xylem:job xylem:math.inverse_lerp
// xylem:function inverse_lerp_go

package examples

func inverse_lerp_go(a float64, b float64, x float64) float64 {
	return (x - a) / (b - a)
}
