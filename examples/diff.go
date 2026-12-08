// xylem:job xylem:math.diff
// xylem:function diff_go

package examples

func diff_go(x float64, y float64) float64 {
	if (x >= y) {
		return x - y
	}
	return y - x
}
