// xylem:job xylem:math.map_range
// xylem:function map_range_go

package examples

func map_range_go(value float64, in_min float64, in_max float64, out_min float64, out_max float64) float64 {
	if (in_max == in_min) {
		return out_min
	}
	var t float64 = (value - in_min) / (in_max - in_min)
	return out_min + (out_max - out_min) * t
}
