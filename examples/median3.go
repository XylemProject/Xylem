// xylem:job xylem:math.median3
// xylem:function median3_go

package examples

func median3_go(x float64, y float64, z float64) float64 {
	var t float64
	if (x > y) { t = x; x = y; y = t; }
	if (y > z) { t = y; y = z; z = t; }
	if (x > y) { t = x; x = y; y = t; }
	return y
}
