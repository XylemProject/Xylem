// xylem:job xylem:math.sign_or_zero
// xylem:function sign_or_zero_go

package examples

func sign_or_zero_go(x float64) float64 {
	if (x < 0.0) { return -1.0; }
	if (x > 0.0) { return 1.0; }
	return 0.0
}
