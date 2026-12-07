// xylem:job xylem:util.clamp
// xylem:function clamp_go

package examples

func clamp_go(value, minimum, maximum int) int {
	if value < minimum {
		return minimum
	}
	if value > maximum {
		return maximum
	}
	return value
}
