// xylem:job xylem:math.noise01
// xylem:function noise01_go

package examples

import "math"

func noise01_go(x float64) float64 {
	var r float64 = math.Mod(x * 12.9898, 1.0)
	if (r < 0.0) {
		r += 1.0
	}
	return math.Abs(r)
}
