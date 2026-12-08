// xylem:job xylem:math.project_2d
// xylem:function project_2d_go

package examples

func project_2d_go(vx, vy, ox, oy float64) (float64, float64) {
	denom := ox*ox + oy*oy
	if denom == 0 {
		return 0.0, 0.0
	}
	scale := (vx*ox + vy*oy) / denom
	return scale * ox, scale * oy
}
