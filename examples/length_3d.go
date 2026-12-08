// xylem:job xylem:math.length_3d
// xylem:function length_3d_go

package examples

import "math"

func length_3d_go(x, y, z float64) float64 {
	return math.Sqrt(x*x + y*y + z*z)
}
