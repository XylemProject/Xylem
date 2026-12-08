// xylem:job xylem:math.cubic_out
// xylem:function cubic_out_go

package examples

func cubic_out_go(t float64) float64 {
	var u float64 = 1.0 - t
	return 1.0 - u * u * u
}
