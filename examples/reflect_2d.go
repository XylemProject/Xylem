// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_go

package examples

func reflect_2d_go(vx, vy, nx, ny float64) (float64, float64) {
	d := vx*nx + vy*ny
	return vx - 2*d*nx, vy - 2*d*ny
}
