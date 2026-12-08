// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_go

package examples

func circle_aabb_go(cx, cy, cr, ax, ay, aw, ah float64) bool {
	// Python min(max(c, a), a + w): max keeps the first unless the second is larger,
	// min keeps the first unless the second is smaller.
	nearestX := cx
	if ax > nearestX {
		nearestX = ax
	}
	if ax+aw < nearestX {
		nearestX = ax + aw
	}
	nearestY := cy
	if ay > nearestY {
		nearestY = ay
	}
	if ay+ah < nearestY {
		nearestY = ay + ah
	}
	dx := cx - nearestX
	dy := cy - nearestY
	return dx*dx+dy*dy <= cr*cr
}
