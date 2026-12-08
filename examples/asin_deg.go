// xylem:job xylem:math.asin_deg
// xylem:function asin_deg_go

package examples

import "math"

func asin_deg_go(x float64) float64 {
	if (x < -1.0 || x > 1.0) { return math.NaN(); }
	return math.Asin(x) * (180.0 / math.Pi)
}
