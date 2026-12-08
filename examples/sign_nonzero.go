// xylem:job xylem:math.sign_nonzero
// xylem:function sign_nonzero_go

package examples

func sign_nonzero_go(x float64) float64 {
	if (x > 0.0) { return 1.0; }
	if (x < 0.0) { return -1.0; }
	return 0.0
}
