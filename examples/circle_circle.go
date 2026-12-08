// xylem:job xylem:physics.circle_circle
// xylem:function circle_circle_go

package examples

func circle_circle_go(c1x, c1y, r1, c2x, c2y, r2 float64) bool {
	dx := c2x - c1x
	dy := c2y - c1y
	reach := r1 + r2
	return dx*dx+dy*dy <= reach*reach
}
