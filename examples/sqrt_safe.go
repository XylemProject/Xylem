// xylem:job xylem:math.sqrt_safe
// xylem:function sqrt_safe_go

package examples

import "math"

func sqrt_safe_go(x float64) float64 {
	if (x < 0.0) { return math.NaN(); }
	return math.Sqrt(x)
}
