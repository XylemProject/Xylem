// xylem:job xylem:math.elastic_in
// xylem:function elastic_in_go

package examples

import "math"

func elastic_in_go(t float64) float64 {
	if (t == 0.0) {
		return 0.0
	}
	if (t == 1.0) {
		return 1.0
	}
	return -math.Pow(2.0, 10.0 * t - 10.0) * math.Sqrt(t * 10.0 - 10.75)
}
