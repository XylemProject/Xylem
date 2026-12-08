// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_go

package examples

import "math"

func wrap_value_go(value float64, low float64, high float64) float64 {
	var span float64 = high - low
	if (span == 0.0) {
		return low
	}
	var offset float64 = value - low
	var r float64 = math.Mod(offset, span)
	if ((r < 0.0 && span > 0.0) || (r > 0.0 && span < 0.0)) {
		r += span
	}
	return low + r
}
