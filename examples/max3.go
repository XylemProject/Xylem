// xylem:job xylem:math.max3
// xylem:function max3_go

package examples

func max3_go(x float64, y float64, z float64) float64 {
	var m float64 = y
	if (x >= y) {
		m = x
	}
	if (m >= z) {
		return m
	}
	return z
}
