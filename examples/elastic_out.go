// xylem:job xylem:math.elastic_out
// xylem:function elastic_out_go

package examples

import "math"

func elastic_out_go(t float64) float64 {
	if (t == 0.0) {
		return 0.0
	}
	if (t == 1.0) {
		return 1.0
	}
	return math.Pow(2.0, -10.0 * t) * math.Sqrt(t * 10.0 - 0.75) + 1.0
}
