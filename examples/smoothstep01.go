// xylem:job xylem:math.smoothstep01
// xylem:function smoothstep01_go

package examples

func smoothstep01_go(t float64) float64 {
	return t * t * (3.0 - 2.0 * t)
}
