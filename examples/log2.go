// xylem:job xylem:math.log2
// xylem:function log2_go

package examples

import "math"

func log2_go(x float64) float64 {
	if (x <= 0.0) {
		return math.NaN()
	}
	return math.Log2(x)
}
