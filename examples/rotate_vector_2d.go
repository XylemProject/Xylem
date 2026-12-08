// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_go

package examples

import "math"

func rotate_vector_2d_go(vx, vy, angle_radians float64) (float64, float64) {
	c := math.Cos(angle_radians)
	s := math.Sin(angle_radians)
	return vx*c - vy*s, vx*s + vy*c
}
