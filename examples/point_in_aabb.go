// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_go

package examples

func point_in_aabb_go(px, py, ax, ay, aw, ah float64) bool {
	return ax <= px && px <= ax+aw && ay <= py && py <= ay+ah
}
