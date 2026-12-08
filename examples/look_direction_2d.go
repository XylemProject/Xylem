// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_go

package examples

import "math"

func look_direction_2d_go(from_x, from_y, to_x, to_y float64) float64 {
	return math.Atan2(to_y-from_y, to_x-from_x)
}
