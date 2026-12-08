// xylem:job xylem:math.sign
// xylem:function sign_go

package examples

func sign_go(value int) int {
	if (value < 0) {
		return -1
	}
	if (value > 0) {
		return 1
	}
	return 0
}
