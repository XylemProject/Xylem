// xylem:job xylem:math.fade
// xylem:function fade_go

package examples

func fade_go(t float64) float64 {
	return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)
}
