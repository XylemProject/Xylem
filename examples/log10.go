// xylem:job xylem:math.log10
// xylem:function log10_go

package examples

import "math"

func log10_go(x float64) float64 {
	if (x <= 0.0) {
		return math.NaN()
	}
	return math.Log10(x)
}
