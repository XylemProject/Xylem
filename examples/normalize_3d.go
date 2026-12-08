// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_go

package examples

import "math"

func normalize_3d_go(x, y, z float64) (float64, float64, float64) {
	length := math.Sqrt(x*x + y*y + z*z)
	if length == 0 {
		return 0.0, 0.0, 0.0
	}
	return x / length, y / length, z / length
}
