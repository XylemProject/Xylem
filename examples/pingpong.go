// xylem:job xylem:math.pingpong
// xylem:function pingpong_go

package examples

import "math"

func pingpong_go(x float64, length float64) float64 {
	var period float64 = 2.0 * length
	var r float64 = math.Mod(x, period)
	if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
		r += period
	}
	return math.Abs(r - length)
}
