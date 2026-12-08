// xylem:job xylem:math.smootherstep01
// xylem:function smootherstep01_go

package examples

func smootherstep01_go(t float64) float64 {
	return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)
}
