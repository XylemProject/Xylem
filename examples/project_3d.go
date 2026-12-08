// xylem:job xylem:math.project_3d
// xylem:function project_3d_go

package examples

func project_3d_go(vx, vy, vz, ox, oy, oz float64) (float64, float64, float64) {
	denom := ox*ox + oy*oy + oz*oz
	if denom == 0 {
		return 0.0, 0.0, 0.0
	}
	scale := (vx*ox + vy*oy + vz*oz) / denom
	return scale * ox, scale * oy, scale * oz
}
