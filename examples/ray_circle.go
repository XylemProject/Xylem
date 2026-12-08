// xylem:job xylem:physics.ray_circle
// xylem:function ray_circle_go

package examples

import "math"

func ray_circle_go(rx, ry, rdx, rdy, cx, cy, cr float64) float64 {
	fx := rx - cx
	fy := ry - cy
	c := fx*fx + fy*fy - cr*cr
	if c <= 0 {
		return 0.0
	}
	a := rdx*rdx + rdy*rdy
	if a == 0 {
		return -1.0
	}
	b := fx*rdx + fy*rdy
	disc := b*b - a*c
	if disc < 0 {
		return -1.0
	}
	t := (-b - math.Sqrt(disc)) / a
	if t < 0 {
		return -1.0
	}
	return t
}
