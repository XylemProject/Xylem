// xylem:job xylem:math.hash01
// xylem:function hash01_go

package examples

import "math"

func hash01_go(x float64) float64 {
	var r float64 = math.Mod(x * 0.1031, 1.0)
	if (r < 0.0) {
		r += 1.0
	}
	return math.Abs(r)
}
