// xylem:job xylem:math.mod
// xylem:function mod_go

package examples

import "math"

func mod_go(x float64, y float64) float64 {
	var r float64 = math.Mod(x, y)
	if ((r < 0.0 && y > 0.0) || (r > 0.0 && y < 0.0)) {
		r += y
	}
	return r
}
