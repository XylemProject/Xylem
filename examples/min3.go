// xylem:job xylem:math.min3
// xylem:function min3_go

package examples

func min3_go(x float64, y float64, z float64) float64 {
	var m float64 = y
	if (x <= y) {
		m = x
	}
	if (m <= z) {
		return m
	}
	return z
}
