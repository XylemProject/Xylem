// xylem:job xylem:math.odd
// xylem:function odd_go

package examples

import "math"

func odd_go(x float64) bool {
	var r float64 = math.Mod(x, 2.0)
	if (r < 0.0) {
		r += 2.0
	}
	return (r != 0.0)
}
