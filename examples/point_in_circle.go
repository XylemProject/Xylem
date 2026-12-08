// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_go

package examples

func point_in_circle_go(px, py, cx, cy, cr float64) bool {
	dx := px - cx
	dy := py - cy
	return dx*dx+dy*dy <= cr*cr
}
