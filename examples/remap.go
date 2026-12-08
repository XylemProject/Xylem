// xylem:job xylem:math.remap
// xylem:function remap_go

package examples

func remap_go(x float64, in_min float64, in_max float64, out_min float64, out_max float64) float64 {
	return (x - in_min) / (in_max - in_min) * (out_max - out_min) + out_min
}
