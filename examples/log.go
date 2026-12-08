// xylem:job xylem:math.log
// xylem:function log_go

package examples

import "math"

func log_go(x float64) float64 {
	if (x <= 0.0) {
		return math.NaN()
	}
	return math.Log(x)
}
