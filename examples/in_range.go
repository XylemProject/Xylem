// xylem:job xylem:math.in_range
// xylem:function in_range_go

package examples

func in_range_go(x float64, low float64, high float64) bool {
	return (low <= x && x <= high)
}
