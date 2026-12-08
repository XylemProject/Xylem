// xylem:job xylem:math.hermite
// xylem:function hermite_go

package examples

func hermite_go(t float64) float64 {
	return t * t * (3.0 - 2.0 * t)
}
