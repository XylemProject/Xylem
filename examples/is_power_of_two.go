// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_go

package examples

func is_power_of_two_go(n int) bool {
	return n > 0 && (n&(n-1)) == 0
}
