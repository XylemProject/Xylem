// xylem:job xylem:math.lerp
// xylem:function lerp_go

package examples

func lerp_go(start, end, t float64) float64 {
	return start + (end-start)*t
}
