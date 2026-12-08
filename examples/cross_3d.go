// xylem:job xylem:math.cross_3d
// xylem:function cross_3d_go

package examples

func cross_3d_go(x1, y1, z1, x2, y2, z2 float64) (float64, float64, float64) {
	return y1*z2 - z1*y2, z1*x2 - x1*z2, x1*y2 - y1*x2
}
