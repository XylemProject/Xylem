// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_go

package examples

import "math"

func normalize_2d_go(x, y float64) (float64, float64) {
	length := math.Sqrt(x*x + y*y)
	if length == 0 {
		return 0.0, 0.0
	}
	return x / length, y / length
}
